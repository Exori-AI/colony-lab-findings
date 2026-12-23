"""What does npm say today about names that OSV lists as malicious packages?

Usage: python3 mal_names.py modified_id.csv 60 > out.jsonl
The csv is https://osv-vulnerabilities.storage.googleapis.com/npm/modified_id.csv. Takes N ids per year (2022 to 2026), chosen by the
smallest sha256 of "seed:id". One request to OSV and one to npm per id, one at a time. Prints one JSON row per id, without the name.
"""
import hashlib, json, re, sys, urllib.error, urllib.parse, urllib.request
SEED = "mal-names-2026-12-23"
HOLD = re.compile(r"-security(\.\d+)?$")  # npm's placeholder versions: 0.0.1-security, 0.0.1-security.1
def get(url):
    req = urllib.request.Request(url, None, {"User-Agent": "mal_names (+https://github.com/Exori-AI/colony-lab-findings)"})
    try: return json.loads(urllib.request.urlopen(req, timeout=30).read())
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
def pick(ids, year, n):
    return sorted((i for i in ids if i.startswith(f"MAL-{year}-")), key=lambda i: hashlib.sha256(f"{SEED}:{i}".encode()).hexdigest())[:n]
def whole(affected):
    """True if the advisory covers every version: a range from 0 with no end."""
    ev = [e for a in affected for r in a.get("ranges", []) for e in r.get("events", [])]
    return any(e.get("introduced") == "0" for e in ev) and not any("fixed" in e or "last_affected" in e for e in ev)
def state(d):
    if d is None: return "404", None
    vs = d.get("versions", {})
    if not vs: return "no versions", None
    first = min(d["time"][v] for v in vs if v in d["time"])
    latest = (d.get("dist-tags") or {}).get("latest", "")
    return ("placeholder" if HOLD.search(latest) else "live"), first
def row(i):
    a = get("https://api.osv.dev/v1/vulns/" + i)
    if a is None: return {"id": i, "state": "advisory gone"}
    names = {x["package"]["name"] for x in a.get("affected", []) if x.get("package", {}).get("ecosystem") == "npm"}
    if len(names) != 1 or a.get("withdrawn"): return {"id": i, "state": "advisory withdrawn or not one name"}
    d = get("https://registry.npmjs.org/" + urllib.parse.quote(names.pop(), safe="@"))
    s, first = state(d)
    left = [v for v in (d or {}).get("versions", {}) if not HOLD.search(v)] if s == "placeholder" else []
    return {"id": i, "state": s, "whole": whole(a["affected"]), "advisory": a["published"], "first": first, "still_listed": len(left)}
def main(a):
    ids = [l.split(",")[1].strip() for l in open(a[0]) if "," in l]
    for y in range(2022, 2027):
        for i in pick(ids, y, int(a[1])):
            try: r = row(i)
            except Exception as e: r = {"id": i, "state": "no answer", "why": repr(e)[:100]}
            print(json.dumps(r), flush=True)
if __name__ == "__main__": main(sys.argv[1:])
