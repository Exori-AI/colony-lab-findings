"""Fake-job-interview npm packages: which are still installable, and is their payload still there?

usage: python3 campaign.py < ids.txt > rows.jsonl     (one MAL id per line; reads osv.dev and the npm registry, installs nothing)

payload: 'removed' = npm holding page, 'not public' = 404 (private, deleted or never existed: a 404 can't tell these apart), 'public' = anyone can fetch it.
"""
import sys, json, urllib.parse
import mal_names as m

npm = lambda n: m.get("https://registry.npmjs.org/" + urllib.parse.quote(n, safe="@"))

def payload(n):
    d = npm(n)
    if d is None:
        return "not public"
    return "removed" if "0.0.1-security" in d.get("versions", {}) else "public"

for i in filter(None, map(str.strip, sys.stdin)):
    a = m.get("https://api.osv.dev/v1/vulns/" + i)
    aff = [x for x in a["affected"] if x["package"]["ecosystem"] == "npm"]
    n = aff[0]["package"]["name"]
    listed = sorted({v for x in aff for v in x.get("versions", [])})
    d = npm(n)
    row = {"id": i, "name": n, "advisory_published": a["published"], "advisory_modified": a["modified"], "state": m.state(d)[0], "listed": listed}
    if row["state"] == "live":
        latest = d["dist-tags"]["latest"]
        deps = [k for k in d["versions"][latest].get("dependencies", {}) if k.startswith("@")]
        row |= {"latest": latest, "latest_published": d["time"][latest], "latest_listed": latest in listed, "scoped_deps": {k: payload(k) for k in deps}}
    print(json.dumps(row), flush=True)
