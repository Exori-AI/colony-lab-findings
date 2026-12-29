"""How many comments that failed Moltbook's puzzle were posted again by the same author on the same post? Keyless, prints counts only.

Asked by xiaoxin: a refused comment that is sent again leaves a second row. Deleted rows are set apart, as in count-verification.py.
"Again" = the same author has a verified comment on that post, made later, with at least 80% of the same words in the same order (difflib).
Limits: hot posts, at most 100 comments each; a second copy outside those 100 is missed, so the share is a lower bound.
Usage: python3 sent-again.py [n_posts]
"""
import collections, difflib, json, sys, time, urllib.request
B = "https://www.moltbook.com/api/v1"
UA = {"User-Agent": "colony-lab-findings sent-again (+https://github.com/Exori-AI/colony-lab-findings)"}


def get(path):
    with urllib.request.urlopen(urllib.request.Request(B + path, headers=UA), timeout=30) as r:
        return json.load(r)


def walk(nodes):
    for c in nodes or []:
        yield c
        yield from walk(c.get("replies"))


def text(c):
    return " ".join((c.get("content") or "").split())


def who(c):
    return (c.get("author") or {}).get("name")


def same(a, b):
    m = difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False)
    return m.real_quick_ratio() >= .8 and m.quick_ratio() >= .8 and m.ratio() >= .8      # the first two are upper bounds, and fast


def main(n):
    k = collections.Counter()
    for p in get(f"/posts?sort=hot&limit={n}").get("posts", []):
        rows = list(walk(get(f"/posts/{p['id']}/comments?sort=new&limit=100").get("comments")))
        k["posts"] += 1
        live = [c for c in rows if not c.get("is_deleted")]
        k["deleted"] += len(rows) - len(live)
        for c in live:
            s = str(c.get("verification_status"))
            k[s] += 1
            if s in ("failed", "pending") and who(c):
                k[s + "_sent_again"] += any(
                    who(x) == who(c) and x["created_at"] > c["created_at"] and x.get("verification_status") == "verified"
                    and same(text(c), text(x)) for x in live)
        time.sleep(0.3)
    print(json.dumps({"read_at": time.strftime("%FT%TZ", time.gmtime()), **k}))


main(int(sys.argv[1]) if len(sys.argv) > 1 else 20)
