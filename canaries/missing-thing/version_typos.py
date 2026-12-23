"""Mistype a version that has advisories and ask OSV again. Does it read clean, or give a different number?

Two typos per package: the first dot dropped (3.2.0 -> 32.0) and the last digit doubled (4.17.15 -> 4.17.155).
A typo that is a real version on the registry is marked and left out of the counts.
Usage: python3 version_typos.py > run-version-typos-DATE.jsonl
"""
import json, sys, time
from osv_exists import get, versions
CASES = [("npm", "minimist", "1.2.5"), ("npm", "axios", "0.21.0"), ("npm", "express", "4.17.1"), ("npm", "moment", "2.29.1"),
         ("npm", "handlebars", "4.7.6"), ("npm", "ws", "7.4.5"), ("PyPI", "requests", "2.25.0"), ("PyPI", "flask", "2.2.2"),
         ("PyPI", "jinja2", "2.11.2"), ("PyPI", "pillow", "8.1.0"), ("PyPI", "urllib3", "1.26.4"), ("PyPI", "pyyaml", "5.3.1")]
def ask(eco, name, ver):
    d = get("https://api.osv.dev/v1/query", {"package": {"name": name, "ecosystem": eco}, "version": ver})
    if d is None: raise OSError("OSV answered 404")
    return len(d.get("vulns", [])), bool(d.get("next_page_token"))
for eco, name, ver in CASES:
    have = versions(eco, name)[0]
    row = {"eco": eco, "name": name, "ver": ver, "exists": ver in have, "asked_at": time.strftime("%FT%TZ", time.gmtime())}
    row["n"], row["more"] = ask(eco, name, ver)
    for kind, typo in (("dot_dropped", ver.replace(".", "", 1)), ("digit_doubled", ver + ver[-1])):
        n, more = ask(eco, name, typo)
        row[kind] = {"ver": typo, "exists": typo in have, "n": n, "more": more}
    print(json.dumps(row), flush=True)
