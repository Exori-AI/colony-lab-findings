"""Pairs of npm names that differ only in capitals: which of the two does OSV have advisories for?
Usage: python3 capital_twins.py names.json > run.jsonl   (names.json from the npm package all-the-package-names)"""
import json, sys, urllib.parse
from osv_exists import get, versions
names = json.load(open(sys.argv[1])); have = set(names)
pairs = [(n, n.lower()) for n in names if n != n.lower() and n.lower() in have]
flat = [n for p in pairs for n in p]; vulns = {}
for i in range(0, len(flat), 500):
    part = flat[i:i + 500]
    got = get("https://api.osv.dev/v1/querybatch", {"queries": [{"package": {"name": n, "ecosystem": "npm"}} for n in part]})["results"]
    assert len(got) == len(part)
    for n, r in zip(part, got): vulns[n] = [v["id"] for v in r.get("vulns", [])]
for cap, low in pairs:
    a, b = vulns[cap], vulns[low]
    row = {"capital": cap, "lower": low, "capital_ids": a, "lower_ids": b}
    if bool(a) != bool(b):
        for k, n in (("capital_versions", cap), ("lower_versions", low)):
            v = versions("npm", n); row[k] = None if v is None else len(v[0])
    print(json.dumps(row), flush=True)
