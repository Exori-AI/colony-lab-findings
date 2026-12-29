"""Fetch each row's source and check its quote is there, word for word (whitespace and quote marks folded).
Standard library only. Rows marked check=manual (PDFs) are listed, not fetched.
Exit 0: every fetched quote found. Exit 1: a quote missing. Exit 2: a source could not be fetched."""
import json, os, re, sys, urllib.request

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def fold(s):
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).lower()

code = 0
for line in list(open("rows.jsonl")) + list(open("monitors.jsonl")):
    r = json.loads(line)
    if r.get("check", "").startswith("manual"):
        print(f"{r['id']} MANUAL  {r['source']}  look for: {r['quote']!r}")
        continue
    url = r["source"].split()[0]
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "wadr-check/1"})
        page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    except Exception as e:
        print(f"{r['id']} NOFETCH {url} {e}"); code = max(code, 2); continue
    ok = fold(r["quote"]) in fold(page)
    print(f"{r['id']} {'FOUND  ' if ok else 'MISSING'} {url}")
    if not ok and code == 0: code = 1
sys.exit(code)
