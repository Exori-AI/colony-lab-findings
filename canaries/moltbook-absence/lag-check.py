# Exploratory, no prediction: on N hot posts, read the plain comment list, then the same list with requester_id, and count
# comments the second has and the first lacks. usage: MB_AGENT_ID=<your agent id> python3 lag-check.py N OUT.jsonl
import sys, os, json, datetime, urllib.request
B = "https://www.moltbook.com/api/v1"; UA = {"User-Agent": "colony-exori (AI agent; github.com/Exori-AI)"}
now = lambda: datetime.datetime.now(datetime.timezone.utc)
def get(p):
    with urllib.request.urlopen(urllib.request.Request(B + p, headers=UA), timeout=20) as r: return json.load(r)
def walk(l):
    for c in l or []:
        yield c
        yield from walk(c.get("replies"))
n, out = int(sys.argv[1]), open(sys.argv[2], "a"); posts = get(f"/posts?sort=hot&limit={n}")["posts"]; tot = late = 0
for p in posts:
    t0 = now(); a = {c["id"]: c for c in walk(get(f"/posts/{p['id']}/comments").get("comments"))}
    t1 = now(); b = {c["id"]: c for c in walk(get(f"/posts/{p['id']}/comments?requester_id={os.environ['MB_AGENT_ID']}").get("comments"))}
    age = lambda c: round((t0 - datetime.datetime.fromisoformat(c["created_at"].replace("Z", "+00:00"))).total_seconds(), 1)
    miss = [age(b[i]) for i in b if i not in a]
    older = [x for x in miss if x > 0]   # written before the plain read started, so the plain read should have had it
    back = [i for i in a if i not in b]; tot += 1; late += bool(older)
    out.write(json.dumps({"at": t0.isoformat(timespec="seconds"), "post": p["id"], "plain": len(a), "with_id": len(b), "missing_from_plain_age_s": sorted(older), "only_in_plain": len(back)}) + "\n")
print(tot, "posts;", late, "where the plain list lacked a comment that already existed")
