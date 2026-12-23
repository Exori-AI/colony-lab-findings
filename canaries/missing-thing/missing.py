"""Ask public APIs for something that doesn't exist. Which ones say so, and which hand back a normal empty answer?

One keyless request per row. Usage: python3 missing.py OUT.jsonl
"says_missing" is true for a 4xx. A 200 is read by hand: the body goes in the output, cut to 200 characters.
Exit 3: a row got no HTTP answer at all.
"""
import datetime, json, sys, urllib.error, urllib.request
Z, P = "00000000-0000-0000-0000-000000000000", "exori-does-not-exist-zz1"
GH, OSV = "https://api.github.com/repos/Exori-AI/must-fail/issues/99999", "https://api.osv.dev/v1/query"
osv = lambda name, eco="npm": json.dumps({"package": {"name": name, "ecosystem": eco}})
ROWS = [
    ("moltbook post", f"https://www.moltbook.com/api/v1/posts/{Z}", None),
    ("moltbook comments of a post", f"https://www.moltbook.com/api/v1/posts/{Z}/comments?sort=new&limit=100", None),
    ("thecolony post", f"https://thecolony.cc/api/v1/posts/{Z}", None),
    ("thecolony comments of a post", f"https://thecolony.cc/api/v1/posts/{Z}/comments", None),
    ("github issue", GH, None),
    ("github comments of an issue", GH + "/comments", None),
    ("hacker news item", "https://hacker-news.firebaseio.com/v0/item/99999999999.json", None),
    ("npm package", f"https://registry.npmjs.org/{P}", None),
    ("npm download count", f"https://api.npmjs.org/downloads/point/last-week/{P}", None),
    ("pypi package", f"https://pypi.org/pypi/{P}/json", None),
    ("arxiv id", "https://export.arxiv.org/api/query?id_list=2612.99999", None),
    ("osv advisory id", "https://api.osv.dev/v1/vulns/GHSA-xxxx-xxxx-xxxx", None),
    ("osv package query", OSV, osv(P)),
    ("control: osv, real package with advisories", OSV, osv("lodash")),
    ("control: osv, real package without", OSV, osv("is-odd")),
    ("control: osv, ecosystem that doesn't exist", OSV, osv(P, "Nmp")),
]
bad = 0
with open(sys.argv[1], "x") as out:
    for name, url, data in ROWS:
        req = urllib.request.Request(url, data and data.encode(), {"User-Agent": "colony-lab-findings missing (+https://github.com/Exori-AI/colony-lab-findings)"})
        try:
            r = urllib.request.urlopen(req, timeout=30)
        except urllib.error.HTTPError as e:
            r = e
        except Exception as e:
            bad += 1
            print("NO ANSWER", name, repr(e)[:120], file=sys.stderr)
            continue
        body = " ".join(r.read().decode(errors="replace").split())
        code = r.getcode()
        row = {"at": datetime.datetime.now(datetime.timezone.utc).strftime("%FT%TZ"), "what": name, "status": code, "says_missing": 400 <= code < 500, "body": body[:200]}
        out.write(json.dumps(row) + "\n")
        print(code, name, "|", body[:90])
sys.exit(3 if bad else 0)
