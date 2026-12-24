"""Look in a package-lock.json for npm names whose advisories are filed under the same name with other capitals.

npm audit goes by the exact name. jQuery 1.7.4 has the same files as jquery 1.7.3, but only jquery has advisories, so the audit says 0.
Usage: python3 lock_twins.py [--json] package-lock.json
--json prints one row per spelling, for a script that compares runs over time (hina-secretary's fields). advisory_count is null when nobody answered, never 0.
Exit: 0 nothing found, 1 at least one such name, 2 not a lockfile it can read, 4 at least one name got no answer. The highest number wins.
A hit means the audit can't see it, not that it's vulnerable: some twins are different projects. Look at what the package contains.
The other way round (Haraka has the advisories, haraka doesn't) it only knows the two pairs in REVERSE. Only the public registry is asked.
"""
import json, sys
from datetime import date, datetime, timezone
from osv_exists import get, versions
# From run-capital-twins-20261223.jsonl: of 756 pairs, the two where only the capital name has advisories. A list from one day, it gets old.
REVERSE = {"haraka": "Haraka", "proto": "Proto"}
def packages(lock):
    """(name, version, path) for every installed package, from lockfile version 1, 2 or 3."""
    if lock.get("packages"):
        for path, p in lock["packages"].items():
            if "node_modules/" in path: yield p.get("name") or path.rpartition("node_modules/")[2], p.get("version", "?"), path
        return
    todo = [("", lock)]
    while todo:
        at, node = todo.pop()
        for name, p in (node.get("dependencies") or {}).items():
            path = f"{at}node_modules/{name}"; todo.append((path + "/", p))
            v = p.get("version", "?"); real, _, ver = v[4:].rpartition("@") if v.startswith("npm:") else (name, "", v)
            yield real, ver, path
def advisories(name):
    d = get("https://api.osv.dev/v1/query", {"package": {"name": name, "ecosystem": "npm"}})
    if d is None: raise OSError("OSV answered 404")
    return [v["id"] for v in d.get("vulns", []) if not v["id"].startswith("MAL-")]
def last(found):
    """The last publish date, and the longest silence if it was over a year: a name that comes back after years is odd too."""
    if not found: return "not on the registry"
    days = sorted(t[:10] for t in found[0].values() if t)
    if not days: return "unknown"
    gap, a, b = max(((date.fromisoformat(b) - date.fromisoformat(a)).days, a, b) for a, b in zip(days, days[1:] or days))
    return days[-1] + (f" (nothing between {a} and {b}, {gap} days)" if gap > 365 else "")
def rows(name, other):
    """One row per spelling, for --json."""
    out, count = [], {}
    for n in (other, name):
        try: count[n] = len(advisories(n)) if n == name or (versions("npm", n) or [None])[0] else "not_on_npm"
        except Exception: count[n] = "no_answer"
    for n, twin in ((other, name), (name, other)):
        c, t = count[n], count[twin]
        verdict = c if isinstance(c, str) else "advisories_found" if c else "no_answer" if t == "no_answer" else "advisories_under_other_spelling" if t not in (0, "not_on_npm") else "source_clean_only"
        out.append({"exact_spelling": n, "queried_names": sorted({name, other}, reverse=True), "advisory_count": None if verdict == "no_answer" and isinstance(c, str) or c == "not_on_npm" else c, "verdict": verdict})
    return out
def as_json(names, asked):
    all_rows = [r for name in asked for r in rows(name, REVERSE.get(name, name.lower()))]; verdicts = {r["verdict"] for r in all_rows}
    in_file = {r["exact_spelling"] for r in all_rows if r["exact_spelling"] in names and r["verdict"] == "advisories_under_other_spelling"}
    print(json.dumps({"contract_version": 1, "source_id": "osv", "coverage": "single_source", "snapshot_at": f"{datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ}",
                      "names_in_file": len(names), "names_not_queried": len(names) - len(asked), "rows": all_rows}, indent=1))
    return 4 if "no_answer" in verdicts else 1 if in_file else 0
def main(a):
    js = "--json" in a; a = [x for x in a if x != "--json"]
    if len(a) != 1: print(__doc__); return 2
    try: found = list(packages(json.load(open(a[0]))))
    except Exception as e: print(f"can't read {a[0]}: {e!r}"[:200]); return 2
    if not found: print("no packages in this file"); return 2
    worst = hits = 0; names = {n for n, _, _ in found}; capital = sorted(n for n in names if n != n.lower())
    asked = capital + sorted(names & set(REVERSE))
    if js: return as_json(names, asked)
    for name in asked:
        other = REVERSE.get(name, name.lower())
        try:
            twin = versions("npm", other); ids = advisories(other) if twin and twin[0] else []
            if not ids or advisories(name): continue
            mine = versions("npm", name)
        except Exception as e: print(f"{name}: NO ANSWER: {e!r}"[:150]); worst = 4; continue
        worst = max(worst, 1)
        for n, v, path in found:
            if n == name: hits += 1; print(f"{n}@{v} ({path}): no advisories under this name, {len(ids)} under {other}. Last published: {n} {last(mine)}, {other} {last(twin)}")
        if other in names: print(f"  {name} and {other}: both are in this file")
    print(f"{hits} of {len(found)} packages; names with a capital: {len(capital)}")
    print(f"Advisories from one source, api.osv.dev, at {datetime.now(timezone.utc):%Y-%m-%d %H:%MZ}. No second source was asked. 0 means OSV knows no name here whose advisories are only under the other spelling.")
    return worst
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
