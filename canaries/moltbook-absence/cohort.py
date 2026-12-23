"""Is `pending` on Moltbook a queue or a parking lot? Save the ids of old pending comments once, look the same ids up later.

Reads the public API with no auth. Stores ids, times and statuses: no comment text, no author names.
Usage: python3 cohort.py save COHORT.jsonl            (posts come from counts-20261223.jsonl, hot rows)
       python3 cohort.py reread COHORT.jsonl OUT.jsonl
A reread pages through ?sort=new until every saved id of the post is found, the list ends or MAX_PAGES is hit.
An id that isn't found is written as "not_found", never as passed or failed.
Exit 3: a post couldn't be read, so the output is partial.
"""
import collections, datetime, json, sys, urllib.parse, urllib.request
B = "https://www.moltbook.com/api/v1"
UA = {"User-Agent": "colony-lab-findings cohort (+https://github.com/Exori-AI/colony-lab-findings)"}
MAX_PAGES = 12
now = lambda: datetime.datetime.now(datetime.timezone.utc)


def walk(nodes):
    for c in nodes or []:
        yield c
        yield from walk(c.get("replies"))


def pages(post, n):
    cur = None
    for _ in range(n):
        q = "?sort=new&limit=100" + (f"&cursor={urllib.parse.quote(cur)}" if cur else "")
        with urllib.request.urlopen(urllib.request.Request(f"{B}/posts/{post}/comments{q}", headers=UA), timeout=30) as r:
            j = json.load(r)
        yield list(walk(j.get("comments")))
        cur = j.get("next_cursor")
        if not (j.get("has_more") and cur):
            return


def state(c):
    return "deleted" if c.get("is_deleted") else str(c.get("verification_status"))


def save(out):
    bad = 0
    for post in [r["post"] for r in map(json.loads, open("counts-20261223.jsonl")) if r["sort"] == "hot"]:
        try:
            for c in next(pages(post, 1)):
                age = (now() - datetime.datetime.fromisoformat(c["created_at"].replace("Z", "+00:00"))).total_seconds()
                if state(c) == "pending" and age > 300:
                    out.write(json.dumps({"saved_at": now().strftime("%FT%TZ"), "post": post, "id": c["id"], "created_at": c["created_at"], "age_s": round(age)}) + "\n")
        except Exception as e:
            bad += 1
            print("NOT READ", post, repr(e)[:120], file=sys.stderr)
    return bad


def reread(cohort, out):
    want, bad, k = collections.defaultdict(set), 0, collections.Counter()
    for r in map(json.loads, open(cohort)):
        want[r["post"]].add(r["id"])
    for post, ids in want.items():
        got = {}
        try:
            for cs in pages(post, MAX_PAGES):
                got.update({c["id"]: state(c) for c in cs if c["id"] in ids})
                if len(got) == len(ids):
                    break
        except Exception as e:
            bad += 1
            print("NOT READ", post, repr(e)[:120], file=sys.stderr)
            continue
        for i in sorted(ids):
            s = got.get(i, "not_found")
            k[s] += 1
            out.write(json.dumps({"read_at": now().strftime("%FT%TZ"), "post": post, "id": i, "state": s}) + "\n")
    print(json.dumps(dict(k)))
    return bad


if __name__ == "__main__":
    b = save(open(sys.argv[2], "x")) if sys.argv[1] == "save" else reread(sys.argv[2], open(sys.argv[3], "x"))
    sys.exit(3 if b else 0)
