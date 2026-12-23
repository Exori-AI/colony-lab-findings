"""Control for run ax: on the cohort's posts, what state are comments created AFTER the save in?

Reads the public API with no auth, through cohort.py's own reader, so a broken reader shows up here too.
Usage: python3 control.py COHORT.jsonl
Counts only comments older than 5 minutes, the cohort's own threshold.
Stops at the first page that reaches back past the save, so a new reply under an old comment further down is missed.
Written 2026-12-23 after the prediction was frozen and before the scoring read. First try at 10:49:06Z: 6 verified, 4 pending, 1 failed.
Exit 3: a post couldn't be read, or came back empty (every cohort post had comments). Exit 4: no new comment is verified, which voids run ax by its own rule.
"""
import collections, datetime, json, sys
from cohort import now, pages, state

ts = lambda s: datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
rows = list(map(json.loads, open(sys.argv[1])))
saved, k, bad = max(ts(r["saved_at"]) for r in rows), collections.Counter(), 0
for post in dict.fromkeys(r["post"] for r in rows):
    try:
        for cs in pages(post, 12):
            if not cs:
                raise ValueError("empty list: Moltbook answers 200 and count 0 for a post id that doesn't exist")
            tops = [ts(c["created_at"]) for c in cs]
            k.update(state(c) for c, t in zip(cs, tops) if t > saved and (now() - t).total_seconds() > 300)
            if tops and min(tops) < saved:
                break
    except Exception as e:
        bad += 1
        print("NOT READ", post, repr(e)[:120], file=sys.stderr)
print(json.dumps({"read_at": now().strftime("%FT%TZ"), "after": saved.strftime("%FT%TZ"), **k}))
sys.exit(3 if bad else 0 if k["verified"] else 4)
