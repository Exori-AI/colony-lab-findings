"""Does the capital-letter package carry the same code as a lowercase version that has advisories?
Usage: python3 twin_code.py run-capital-twins-20261223.jsonl > run.jsonl   (pairs where only the lowercase name has a non-malware advisory)"""
import hashlib, io, json, sys, tarfile, urllib.parse, urllib.request
from osv_exists import get

def packument(n): return get("https://registry.npmjs.org/" + urllib.parse.quote(n, safe="@"))
def files(url):
    raw = urllib.request.urlopen(url, timeout=60).read()
    if len(raw) > 40e6: return None
    t = tarfile.open(fileobj=io.BytesIO(raw), mode="r:*")
    return {m.name: hashlib.sha256(t.extractfile(m).read()).hexdigest() for m in t if m.isfile() and m.name.endswith(".js") and m.size}

for line in open(sys.argv[1]):
    if not line.strip(): continue
    d = json.loads(line); ids = d["lower_ids"]
    if d["capital_ids"] or not any(not i.startswith("MAL-") for i in ids) or not d.get("capital_versions") or not d.get("lower_versions"): continue
    row = {"capital": d["capital"], "lower": d["lower"]}
    try:
        c, l = packument(d["capital"]), packument(d["lower"])
        v = c["dist-tags"]["latest"]; when = c["time"][v]
        mine = files(c["versions"][v]["dist"]["tarball"]); row.update(version=v, published=when, js_files=len(mine), deprecated=bool(c["versions"][v].get("deprecated")))
        # the same version number if there is one, and the lowercase releases just before and just after by date
        byd = sorted((l["time"][x], x) for x in l["versions"])
        near = [x for t, x in byd if t <= when][-1:] + [x for t, x in byd if t > when][:1]
        best = None
        for x in dict.fromkeys(([v] if v in l["versions"] else []) + near):
            other = set(files(l["versions"][x]["dist"]["tarball"]).values())
            same = sum(h in other for h in mine.values())
            if best is None or same > best[1]: best = (x, same)
        if best:
            adv = get("https://api.osv.dev/v1/query", {"package": {"name": d["lower"], "ecosystem": "npm"}, "version": best[0]}).get("vulns", [])
            row.update(lower_version=best[0], same_js=best[1], advisories=[a["id"] for a in adv])
    except Exception as e: row["error"] = repr(e)[:200]
    print(json.dumps(row), flush=True)
