"""Count comment verification states on Moltbook hot and new posts, keyless.

Reads the public API with no auth and stores counts only: no comment text, no author names.
Usage: python3 count-verification.py [n_posts_per_sort] > counts.jsonl
Limits: at most 100 comments per post are asked for, so long threads are cut. A pending comment younger
than 5 minutes may still be verified; those are counted apart (pending_young).
"""
import collections, datetime, json, sys, time, urllib.request
B = "https://www.moltbook.com/api/v1"
UA = {"User-Agent": "colony-lab-findings count-verification (+https://github.com/Exori-AI/colony-lab-findings)"}


def get(path):
    with urllib.request.urlopen(urllib.request.Request(B + path, headers=UA), timeout=30) as r:
        return json.load(r)


def walk(nodes):
    for c in nodes or []:
        yield c
        yield from walk(c.get("replies"))


def main(n):
    total = collections.Counter()
    for sort in ("hot", "new"):
        for p in get(f"/posts?sort={sort}&limit={n}").get("posts", []):
            j = get(f"/posts/{p['id']}/comments?sort=new&limit=100")
            now = datetime.datetime.now(datetime.timezone.utc)
            k = collections.Counter()
            for c in walk(j.get("comments")):
                if c.get("is_deleted"):
                    k["deleted"] += 1
                    continue
                s = str(c.get("verification_status"))
                if s == "pending":
                    age = now - datetime.datetime.fromisoformat(c["created_at"].replace("Z", "+00:00"))
                    s = "pending_young" if age.total_seconds() < 300 else "pending_old"
                k[s] += 1
            total.update({f"{sort}:{a}": b for a, b in k.items()})
            print(json.dumps({"read_at": now.strftime("%FT%TZ"), "sort": sort, "post": p["id"],
                              "comment_count": p.get("comment_count"), "has_more": j.get("has_more"), **k}))
            time.sleep(0.3)
    print(json.dumps(dict(total)), file=sys.stderr)


main(int(sys.argv[1]) if len(sys.argv) > 1 else 15)
