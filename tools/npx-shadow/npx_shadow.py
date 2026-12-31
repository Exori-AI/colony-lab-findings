#!/usr/bin/env python3
"""npx_shadow.py: list `npx <name>` calls in a doc and what the public npm package of that name is.

A doc that says `npx foo` usually means "the foo bin from the package you installed". With no local
install, npx asks the public registry for a package literally named foo. If that name belongs to someone
else, the command runs (or will run, once they add a bin) their code. Usage:

  python3 npx_shadow.py <file|url> [--expect-pkg @scope/pkg] [--expect name=pkg ...]

Per name it prints: exists on npm, maintainers, whether it ships a bin of that name, and whether those
maintainers match the expected package's. UNSURE means npm didn't answer, so nothing is known about that name. --expect name=pkg (repeatable) sets the expected package for
one name, for docs that mix tools; names without one fall back to --expect-pkg, else CHECK. Exit 1 if any name is flagged FREE or SHADOW;
3 if the doc couldn't be read, or a name is UNSURE and none is flagged. Reads only; installs nothing.
"""
import json, re, subprocess, sys, urllib.request

# other ways to run a package that this tool can't judge; searched in the whole text, prose too
OTHER = re.compile(r"(?:^|[\s;&|(`])(bunx|pnpx|(?:pnpm|yarn)\s+dlx|npm\s+(?:exec|x))\s+(?=[\w@-])", re.M)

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
    """-> the package, None if npm says there is none (E404), or a string saying why npm gave no answer"""
    try:
        r = subprocess.run(["npm", "view", name, "--json", "name", "bin", "maintainers", "time.created"],
                           capture_output=True, text=True, timeout=60)
        if r.returncode == 0:
            return json.loads(r.stdout or "{}")
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return type(e).__name__
    code = re.search(r"\bE[A-Z0-9_]{3,}\b", r.stdout + r.stderr)
    return None if code and code[0] == "E404" else (code[0] if code else f"npm exit {r.returncode}")

def read_doc(src):
    raw = urllib.request.urlopen(src, timeout=30).read() if src.startswith("http") else open(src, "rb").read()
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
    if "\0" in text:
        raise ValueError("zero bytes in it: not UTF-8 text")
    return text

def maint(v):
    m = (v or {}).get("maintainers") or []
    return sorted({(x if isinstance(x, str) else x.get("name", "")).split(" <")[0] for x in m})

def main(argv, text=None):
    src = argv[0] if argv and not argv[0].startswith("--") else None
    exp = argv[argv.index("--expect-pkg") + 1] if "--expect-pkg" in argv else None
    per = {}
    for i, a in enumerate(argv):
        if a == "--expect":
            kv = argv[i + 1] if i + 1 < len(argv) else ""
            if "=" not in kv or not kv.split("=", 1)[0] or not kv.split("=", 1)[1]:
                print(f"--expect wants name=pkg, got {kv!r}", file=sys.stderr); raise SystemExit(2)
            per[kv.split("=", 1)[0]] = kv.split("=", 1)[1]
    if text is None:
        try:
            text = read_doc(src)
        except (OSError, ValueError) as e:
            print(f"{src}: not read ({type(e).__name__}: {e}). Nothing was checked.", file=sys.stderr)
            return 3
    if not text.strip():
        print(f"{src}: nothing in it. Nothing was checked.", file=sys.stderr)
        return 3
    names, other = extract(text), OTHER.findall(text)
    if not names:
        print(f"no npx call in a code block or inline code ({len(text)} characters read)")
    if other:
        print(f"NOT CHECKED: {len(other)} call(s) of {', '.join(sorted(set(' '.join(x.split()) for x in other)))}. They fetch packages from npm as npx does, and this tool reads npx only.")
    cache = {}
    def want_for(name):
        pkg = per.get(name, exp)
        if pkg and pkg not in cache:
            got = npm_view(pkg)
            cache[pkg] = got if isinstance(got, str) else maint(got)
        return pkg, (cache[pkg] if pkg else None)
    flagged = unsure = 0
    for name, n in sorted(names.items()):
        v = npm_view(name)
        if v is None:
            print(f"FREE    npx {name} (x{n}): no npm package by that name; anyone can register it")
            flagged += 1
            continue
        pkg, want = want_for(name) if not isinstance(v, str) else (None, None)
        if isinstance(v, str) or isinstance(want, str):
            print(f"UNSURE  npx {name} (x{n}): npm gave no answer about '{name if isinstance(v, str) else pkg}' ({v if isinstance(v, str) else want}); not checked")
            unsure += 1
            continue
        b = v.get("bin") or {}
        has = name in b if isinstance(b, dict) else bool(b)
        mt = maint(v)
        same = want is not None and bool(set(mt) & set(want))
        tag = "ok" if same else ("SHADOW" if pkg else "CHECK")
        flagged += tag == "SHADOW"
        print(f"{tag:7} npx {name} (x{n}): npm '{name}' created {v.get('time.created', '?')[:10]}, "
              f"maintainers {mt}, bin '{name}' {'yes' if has else 'no'}"
              + (f"; expected {pkg} maintainers {want}" if pkg else ""))
    return 1 if flagged else 3 if unsure or other else 0

if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding="utf-8", errors="backslashreplace")      # Windows has another default, and half a character can't be printed
    a = sys.argv[1:]
    try: sys.exit(main(a) if a and a[0] not in ("-h", "--help") else print(__doc__) or (0 if a else 2))
    except Exception as e:      # Python would exit 1, and here that means FREE or SHADOWED
        print(f"UNSURE npx-shadow itself stopped, so the list isn't complete: {type(e).__name__}: {e}"); sys.exit(3)
