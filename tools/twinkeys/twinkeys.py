#!/usr/bin/env python3
"""twinkeys: find keys written twice in the same JSON object. Python, Node and Claude Code keep the last one and say nothing.

Usage: twinkeys.py [--quiet] [file or folder ...]
  A file is read as JSON whatever its name. In a folder, every *.json below it is read (.git and node_modules are skipped).
  With no argument: the settings Claude Code reads here (.claude/settings.json, .claude/settings.local.json, .mcp.json,
  ~/.claude/settings.json), those that exist.
Exit: 0 every file was read and no key is repeated, 1 a repeated key, 2 usage,
      3 nothing repeated in what was read, but a file couldn't be read, or there was no file to read.
"""
import json, os, sys

class Obj(list):
    """An object as its list of (key, value) pairs, so a repeated key survives parsing."""

def not_json(word): raise ValueError(f"{word} isn't JSON")  # Python's own reader takes NaN and Infinity

def number(s):
    try: return int(s)
    except ValueError: return s  # more digits than Python will turn into a number

def plain(v):
    if isinstance(v, Obj): return {k: plain(x) for k, x in v}
    return [plain(x) for x in v] if isinstance(v, list) else v

def short(v):
    s = json.dumps(plain(v), ensure_ascii=False)
    return s if len(s) <= 90 else s[:87] + "..."

def twins(v, path="$"):
    if isinstance(v, Obj):
        seen = {}
        for k, x in v: seen.setdefault(k, []).append(x)
        for k, xs in seen.items():
            here = f"{path}.{k}" if k.isidentifier() else f"{path}[{json.dumps(k, ensure_ascii=False)}]"
            if len(xs) > 1: yield here, xs
            for i, x in enumerate(xs): yield from twins(x, here + (f"(copy {i + 1})" if len(xs) > 1 else ""))
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from twins(x, f"{path}[{i}]")

def files(args):
    for a in args:
        if os.path.isdir(a):
            for d, subs, names in os.walk(a, onerror=lambda e: bad.append((e.filename, e.strerror))):
                subs[:] = sorted(s for s in subs if s not in (".git", "node_modules"))
                yield from (os.path.join(d, n) for n in sorted(names) if n.endswith(".json"))
        else: yield a

bad = []

def main(argv):
    if "-h" in argv or "--help" in argv: print(__doc__.strip()); return 0
    quiet = "--quiet" in argv
    args = [a for a in argv if a != "--quiet"]
    if any(a.startswith("--") for a in args): print(__doc__.strip(), file=sys.stderr); return 2
    if not args:
        args = [p for p in (".claude/settings.json", ".claude/settings.local.json", ".mcp.json",
                            os.path.expanduser("~/.claude/settings.json")) if os.path.lexists(p)]
    read = found = 0
    for p in files(args):
        try:
            with open(p, encoding="utf-8-sig") as f: v = json.load(f, object_pairs_hook=Obj, parse_constant=not_json, parse_int=number)
            hits = list(twins(v))
        except (OSError, ValueError, RecursionError) as e:
            bad.append((p, f"{type(e).__name__}: {e}")); continue
        read += 1
        for where, xs in hits:
            found += 1
            same = all(plain(x) == plain(xs[0]) for x in xs)
            print(f"{p}: {where} is written {len(xs)} times" + (", each time the same" if same else ""))
            for i, x in enumerate(xs): print(f"    {i + 1}: {short(x)}")
    for p, why in bad: print(f"{p}: NOT READ, {why}", file=sys.stderr)
    if not quiet: print(f"read {read}, not read {len(bad)}, repeated keys {found}")
    return 1 if found else 3 if bad or not read else 0

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
