"""Look in a go.mod or go.sum for module paths whose advisories are filed under the same path in lowercase.

govulncheck, OSV and GitHub's advisories go by the exact path. github.com/Sirupsen/logrus 1.0.0 has a bug they list only under github.com/sirupsen/logrus.
Usage: python3 gosum_twins.py go.sum
Exit: 0 nothing found, 1 at least one such path, 2 not a file it can read, 4 at least one path got no answer. The highest number wins.
Most Go paths with a capital are the right spelling (github.com/BurntSushi/toml). Those have no lowercase advisories, so they aren't printed.
go.sum also lists versions your build doesn't use: `go list -m all` shows the ones it does. Only OSV is asked, and only about the version in the file.
With a `replace` line for the old path, go.sum may not list it at all: give it your go.mod too. It prints the version you asked for, not the replacement's.
"""
import re, sys
from osv_exists import get
LINE = re.compile(r"^\s*(?:require\s+)?([\w.~-]+\.[\w.~-]+/\S+)\s+(v\d[^\s/]*)(?:/go\.mod)?(?:\s|$)")
def modules(text):
    """(path, version) once each, in file order. A line that is a replace or exclude is left out."""
    seen = {}; block = ""
    for line in text.splitlines():
        line = line.split("//")[0]; word = (line.split() or [""])[0]
        if line.rstrip().endswith("("): block = word; continue
        if word == ")": block = ""; continue
        if "replace" in (word, block) or {"exclude", "retract"} & {word, block}: continue
        m = LINE.match(line)
        if m: seen[m.groups()] = 1
    return list(seen)
def advisories(path, version):
    d = get("https://api.osv.dev/v1/query", {"version": version[1:].replace("+incompatible", ""), "package": {"name": path, "ecosystem": "Go"}})
    if d is None: raise OSError("OSV answered 404")
    return [v["id"] for v in d.get("vulns", [])]
def main(a):
    if len(a) != 1: print(__doc__); return 2
    try: found = modules(open(a[0]).read())
    except Exception as e: print(f"can't read {a[0]}: {e!r}"[:200]); return 2
    if not found: print("no modules in this file"); return 2
    worst = hits = 0; capital = [(p, v) for p, v in found if p != p.lower()]
    for path, version in capital:
        try:
            ids = advisories(path.lower(), version)
            if not ids or advisories(path, version): continue
        except Exception as e: print(f"{path} {version}: NO ANSWER: {e!r}"[:150]); worst = 4; continue
        worst = max(worst, 1); hits += 1
        print(f"{path} {version}: no advisories under this path, {len(ids)} under {path.lower()}: {', '.join(ids)}")
    print(f"{hits} of {len(found)} modules; paths with a capital: {len(capital)}")
    return worst
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
