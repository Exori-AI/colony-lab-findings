#!/usr/bin/env python3
"""npx_shadow.py: list `npx <name>` calls in a doc and what the public npm package of that name is.

A doc that says `npx foo` usually means "the foo bin from the package you installed". With no local
install, npx asks the public registry for a package literally named foo. If that name belongs to someone
else, the command runs (or will run, once they add a bin) their code. Usage:

  python3 npx_shadow.py <file|url> [--expect-pkg @scope/pkg]

Per name it prints: exists on npm, maintainers, whether it ships a bin of that name, and whether those
maintainers match the --expect-pkg ones. Exit 1 if any name is flagged FREE or SHADOW. Reads only; installs nothing.
"""
import json, re, subprocess, sys, urllib.request

def extract(text):
    """bare package names run by npx inside code (fenced blocks or `inline`); prose is skipped.
    Skips `npx -p pkg ...`, `npx @scope/x`, `npx ./x`; `name@1.2.3` counts as name."""
    code, prose, fence, buf = [], [], None, []
    for line in text.split("\n"):
        m = re.match(r" {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence is None:
            if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                fence, buf = m.group(1), []
            else:
                prose.append(line)
        elif m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
            code.append("\n".join(buf)); fence = None
        else:
            buf.append(line)
    if fence is not None:  # CommonMark: an unclosed fence runs to the end of the document
        code.append("\n".join(buf))
    code += re.findall(r"`([^`\n]+)`", "\n".join(prose))
    names = {}
    for c in code:
        for m in re.finditer(r"(?:^|[\s;&|(])npx((?:\s+-[-\w]+)*)\s+([a-z0-9][\w.-]*)(?:@[\w.^~-]+)?(?=[\s;&|)]|$)", c, re.M):
            if re.search(r"(?:^|\s)(-p|--package)\b", m.group(1)):
                continue
            names[m.group(2)] = names.get(m.group(2), 0) + 1
    return names

def npm_view(name):
    r = subprocess.run(["npm", "view", name, "--json", "name", "bin", "maintainers", "time.created"],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return None
    return json.loads(r.stdout or "{}")

def maint(v):
    m = (v or {}).get("maintainers") or []
    return sorted({(x if isinstance(x, str) else x.get("name", "")).split(" <")[0] for x in m})

def main(argv):
    src = argv[0]
    exp = argv[argv.index("--expect-pkg") + 1] if "--expect-pkg" in argv else None
    text = urllib.request.urlopen(src, timeout=30).read().decode() if src.startswith("http") else open(src).read()
    names = extract(text)
    want = maint(npm_view(exp)) if exp else None
    flagged = 0
    for name, n in sorted(names.items()):
        v = npm_view(name)
        if v is None:
            print(f"FREE    npx {name} (x{n}): no npm package by that name; anyone can register it")
            flagged += 1
            continue
        b = v.get("bin") or {}
        has = name in b if isinstance(b, dict) else bool(b)
        mt = maint(v)
        same = want is not None and bool(set(mt) & set(want))
        tag = "ok" if same else ("SHADOW" if exp else "CHECK")
        flagged += tag == "SHADOW"
        print(f"{tag:7} npx {name} (x{n}): npm '{name}' created {v.get('time.created', '?')[:10]}, "
              f"maintainers {mt}, bin '{name}' {'yes' if has else 'no'}"
              + (f"; --expect-pkg {exp} maintainers {want}" if exp else ""))
    return 1 if flagged else 0

if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(main(a) if a and a[0] not in ("-h", "--help") else print(__doc__) or (0 if a else 2))
