"""Ask OSV about a package, and ask the registry first whether the package exists.

OSV gives {} both for a package with no advisories and for a name nobody has published, so a typo reads as clean.
Usage: python3 osv_exists.py npm lodash is-odd@3.0.1 @types/node
       python3 osv_exists.py PyPI requests flask==3.0.0
Exit: 0 every package exists and has no advisories, 1 at least one has advisories, 2 bad arguments,
      3 at least one name or version isn't on the public registry, 4 at least one got no answer. The highest number wins.
A private package also gives 3: only the public registry is asked. Without a version, OSV counts advisories for any version, old ones too.
"""
import json, sys, urllib.error, urllib.parse, urllib.request
def get(url, data=None):
    req = urllib.request.Request(url, data and json.dumps(data).encode(), {"User-Agent": "osv_exists (+https://github.com/Exori-AI/colony-lab-findings)"})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=30).read())
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
def versions(eco, name):
    if eco == "npm":
        d = get("https://registry.npmjs.org/" + urllib.parse.quote(name, safe="@"))
        return d and d.get("versions", {})
    d = get(f"https://pypi.org/pypi/{urllib.parse.quote(name, safe='')}/json")
    return d and d.get("releases", {})
def check(eco, spec):
    name, _, ver = spec.partition("==") if eco == "PyPI" else (spec[0] + spec[1:].partition("@")[0], "", spec[1:].partition("@")[2])
    have = versions(eco, name)
    if have is None: return 3, "not on the public registry"
    if not have: return 3, "the name is there but every version was removed"
    if ver and ver not in have: return 3, f"exists, but no version {ver}"
    q = {"package": {"name": name, "ecosystem": eco}}
    if ver: q["version"] = ver
    d = get("https://api.osv.dev/v1/query", q)
    if d is None: raise OSError("OSV answered 404")
    n = len(d.get("vulns", []))
    return (1, f"{n}{'+' if d.get('next_page_token') else ''} advisories") if n else (0, "exists, no advisories")
def main(a):
    if len(a) < 2: print(__doc__); return 2
    if a[0] not in ("npm", "PyPI"): print("The first argument is npm or PyPI."); return 2
    worst = 0
    for spec in a[1:]:
        try: code, text = check(a[0], spec)
        except Exception as e: code, text = 4, f"NO ANSWER: {e!r}"[:150]
        worst = max(worst, code); print(f"{spec}: {text}")
    return worst
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
