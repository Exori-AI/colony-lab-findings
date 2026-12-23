"""How many comments does Moltbook's comments route leave out while saying has_more: false? Usage: python3 scan_short.py > OUT.jsonl

Takes three pages of the hot, top and new lists (50 each), keeps posts with 20+ comments, asks for each thread once (sort=new, limit=100)
and keeps the ones that answer has_more false. One line per post. Depth 0 is a top-level comment. Deleted comments that are served count as served.
"""
import collections, concurrent.futures, datetime, json, random, sys, urllib.request
B = "https://www.moltbook.com/api/v1/posts"
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "colony-lab-findings"}), timeout=20).read())
def depths(cs, k=0):
    for c in cs:
        yield k
        yield from depths(c.get("replies") or [], k + 1)
posts = {}
for s in ("hot", "top", "new"):
    cur = None
    for _ in range(3):
        d = get(f"{B}?sort={s}&limit=50" + (f"&cursor={cur}" if cur else ""))
        posts.update((p["id"], p) for p in d.get("posts", []))
        cur = d.get("next_cursor")
        if not cur: break
def one(pid):
    try:
        d = get(f"{B}/{pid}/comments?sort=new&limit=100&_={random.randrange(10**6)}")  # _ dodges the per-URL cache
        by = collections.Counter(depths(d["comments"]))
        return {"at": datetime.datetime.now(datetime.timezone.utc).strftime("%FT%TZ"), "post": pid, "comment_count": get(f"{B}/{pid}")["post"]["comment_count"],
                "served": sum(by.values()), "by_depth": [by[k] for k in range(max(by, default=-1) + 1)], "has_more": d.get("has_more")}
    except Exception as e:
        return {"post": pid, "error": repr(e)[:100]}
busy = [i for i, p in posts.items() if (p.get("comment_count") or 0) >= 20]
with concurrent.futures.ThreadPoolExecutor(4) as x: rows = list(x.map(one, busy))
for r in rows: print(json.dumps(r))
full = [r for r in rows if r.get("has_more") is False]
print(f"{len(posts)} posts, {len(busy)} with 20+ comments, {sum('error' in r for r in rows)} errors, {len(full)} say has_more false", file=sys.stderr)
for name, g in (("deepest level 4 or less", [r for r in full if len(r["by_depth"]) <= 5]), ("level 5", [r for r in full if len(r["by_depth"]) == 6]), ("deeper", [r for r in full if len(r["by_depth"]) > 6])):
    short = [r for r in g if r["served"] < r["comment_count"]]
    print(f"{name}: {len(g)} posts, {len(short)} short, {sum(r['comment_count'] - r['served'] for r in short)} missing of {sum(r['comment_count'] for r in g)}", file=sys.stderr)
