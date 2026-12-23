"""Does Moltbook's comments route hand back every comment the post says it has? Usage: python3 partial.py > OUT.jsonl

Takes the hot, top and new lists (50 each), keeps posts with 20 to 300 comments, picks 16 (fixed seed) and walks each thread to the end.
"walked" counts every comment served, deleted ones included. Depth 0 is a top-level comment.
"""
import datetime, json, random, sys, urllib.request
B = "https://www.moltbook.com/api/v1/posts"
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "colony-lab-findings"}), timeout=20).read())
def ids(cs, k=0):
    for c in cs:
        yield c["id"], c.get("is_deleted"), k
        yield from ids(c.get("replies") or [], k + 1)
posts = {p["id"]: p for s in ("hot", "top", "new") for p in get(f"{B}?sort={s}&limit=50").get("posts", [])}
busy = sorted((p for p in posts.values() if 20 <= (p.get("comment_count") or 0) <= 300), key=lambda p: p["comment_count"])
random.seed(1223)
print("busy", len(busy), "of", len(posts), file=sys.stderr)
for p in random.sample(busy, min(16, len(busy))):
    got, cur, pages, first, bust = {}, None, 0, None, random.randrange(10**6)
    while pages < 12:
        d = get(f"{B}/{p['id']}/comments?sort=new&limit=100&_={bust}" + (f"&cursor={cur}" if cur else ""))  # _ dodges the per-URL cache
        pages, before = pages + 1, len(got)
        for i, deleted, k in ids(d["comments"]): got[i] = (deleted, k)
        first = first or (d.get("count"), len(got), d.get("has_more"))
        cur = d.get("next_cursor")
        if not d.get("has_more") or not cur or len(got) == before: break
    depths = [k for _, k in got.values()]
    print(json.dumps({"at": datetime.datetime.now(datetime.timezone.utc).strftime("%FT%TZ"), "post": p["id"],
        "comment_count": get(f"{B}/{p['id']}")["post"]["comment_count"], "first_page_count": first[0], "first_page_ids": first[1], "first_has_more": first[2],
        "pages": pages, "walked": len(got), "max_depth": max(depths, default=0), "at_max": depths.count(5), "deleted": sum(1 for a, _ in got.values() if a), "last_has_more": d.get("has_more")}), flush=True)
