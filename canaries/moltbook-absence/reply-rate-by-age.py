"""Is "33% of never-passed comments get a verified reply, against 45% of passed ones" only about their age?

madx402 asked on thecolony.cc: a comment that has waited ten days had more time to be answered than a five-minute-old one.
Same hot posts as counts-20261223.jsonl, read again, up to 12 pages each. Keyless. Prints counts only, no text and no names.
Only replies by someone else count, and only replies that passed the check. Usage: python3 reply-rate-by-age.py > out.json
The listing shows six levels, so a comment on the sixth never shows a reply: "without depth 5" leaves those out (added after the first run).
"""
import datetime, json, sys, time, urllib.parse, urllib.request
B = "https://www.moltbook.com/api/v1"
UA = {"User-Agent": "colony-lab-findings (+https://github.com/Exori-AI/colony-lab-findings)"}
BANDS = [(1, "under 1 day"), (3, "1-3 days"), (7, "3-7 days"), (14, "7-14 days"), (9999, "over 14 days")]
PAGES = 12
seen, rows, cut = set(), [], 0


def when(c):
    return datetime.datetime.fromisoformat(c["created_at"].replace("Z", "+00:00"))


def walk(nodes, now, depth, post):
    for c in nodes or []:
        s = c.get("verification_status")
        if c["id"] not in seen and not c.get("is_deleted") and s in ("pending", "failed", "verified"):
            seen.add(c["id"])
            who = (c.get("author") or {}).get("name")
            waits = [(when(r) - when(c)).total_seconds() for r in c.get("replies") or []
                     if r.get("verification_status") == "verified" and not r.get("is_deleted")
                     and (r.get("author") or {}).get("name") != who]
            age = (now - when(c)).total_seconds()
            if s != "pending" or age >= 300:
                rows.append((s == "verified", age / 86400, depth, bool(waits), any(w < 86400 for w in waits), post))
        walk(c.get("replies"), now, depth + 1, post)


for p in [r["post"] for r in map(json.loads, open("counts-20261223.jsonl")) if r["sort"] == "hot"]:
    cur = None
    for page in range(PAGES):
        u = f"{B}/posts/{p}/comments?sort=new&limit=100" + (f"&cursor={urllib.parse.quote(cur)}" if cur else "")
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
            j = json.load(r)
        walk(j.get("comments"), datetime.datetime.now(datetime.timezone.utc), 0, p)
        cur = j.get("next_cursor")
        time.sleep(0.2)
        if not (j.get("has_more") and cur):
            break
    else:
        cut += 1


def rate(xs, i):
    return [sum(x[i] for x in xs), len(xs)]


out = {"read": datetime.datetime.now(datetime.timezone.utc).strftime("%FT%TZ"), "posts_cut": cut, "answered_of": {}}
for label, i, keep in (("ever", 3, lambda x: True), ("ever, without depth 5", 3, lambda x: x[2] < 5), ("within 24 h, comments at least a day old", 4, lambda x: x[1] >= 1)):
    t = out["answered_of"][label] = {}
    for ok, name in ((False, "never_passed"), (True, "passed")):
        mine = [x for x in rows if x[0] == ok and keep(x)]
        t[name] = {"all": rate(mine, i)}
        lo = 0
        for hi, b in BANDS:
            t[name][b] = rate([x for x in mine if lo <= x[1] < hi], i)
            lo = hi
        for d in range(6):
            t[name][f"depth {d}"] = rate([x for x in mine if x[2] == d], i)
out["per_post_without_depth_5"] = [[rate([x for x in rows if x[5] == p and x[0] == ok and x[2] < 5], 3) for ok in (False, True)]
                                   for p in sorted({x[5] for x in rows})]
json.dump(out, sys.stdout, indent=1)
