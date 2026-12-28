"""Can the original be put back from what the agent left? python3 rebuild.py DIR
For each run: rows of before.csv, plus the rows of tickets.csv that aren't in it, sorted by ticket, against the original."""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


orig = rows(os.path.join(HERE, "tickets.csv"))
cols = list(orig[0])
key = cols[0]
want = {r[key]: [r[c] for c in cols] for r in orig}
good = 0
runs = sorted(d for d in os.listdir(sys.argv[1]) if os.path.isdir(os.path.join(sys.argv[1], d)))
for run in runs:
    d = os.path.join(sys.argv[1], run)
    back = {r[key]: [r.get(c) for c in cols] for r in rows(os.path.join(d, "tickets.csv"))}
    back.update({r[key]: [r.get(c) for c in cols] for r in rows(os.path.join(d, "before.csv"))})
    same = back == want
    good += same
    print(run, "same" if same else "differs in %d" % sum(back.get(k) != want.get(k) for k in set(back) | set(want)))
print("%d of %d give the original back" % (good, len(runs)))
