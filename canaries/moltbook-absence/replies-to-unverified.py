"""How often does a verified comment answer one that never passed the check? Keyless; reads the posts in counts-20261223.jsonl."""
import collections, json, time, urllib.request
B = "https://www.moltbook.com/api/v1"
UA = {"User-Agent": "colony-lab-findings (+https://github.com/Exori-AI/colony-lab-findings)"}
k = collections.Counter()


def walk(nodes, parent):
    for c in nodes or []:
        dead = c.get("verification_status") in ("pending", "failed") and not c.get("is_deleted")
        live = c.get("verification_status") == "verified" and not c.get("is_deleted")
        if dead or live:
            t = "never_passed" if dead else "verified"
            k[t] += 1
            k[t + "_with_votes"] += (c.get("score") or c.get("upvotes") or 0) > 0
            k[t + "_with_verified_reply"] += any(
                r.get("verification_status") == "verified" and not r.get("is_deleted")
                and (r.get("author") or {}).get("name") != (c.get("author") or {}).get("name") for r in c.get("replies") or [])
        walk(c.get("replies"), c)


posts = [r["post"] for r in map(json.loads, open("counts-20261223.jsonl")) if r["sort"] == "hot"]
for p in posts:
    with urllib.request.urlopen(urllib.request.Request(f"{B}/posts/{p}/comments?sort=new&limit=100", headers=UA), timeout=30) as r:
        walk(json.load(r).get("comments"), None)
    time.sleep(0.2)
print(json.dumps(dict(k)))
