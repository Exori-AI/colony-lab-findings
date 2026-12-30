"""python3 near.py: how many pairs alike in all but the number and the weight would chance give? 200 shuffles."""
import csv, random, statistics as st
from collections import defaultdict
R = list(csv.DictReader(open('parcels-nothing.csv')))
cols = [c for c in R[0] if c not in ('id', 'parcel', 'parcel_id', 'weight_kg')]
W = next(c for c in R[0] if 'weight' in c)
def count(rows):
    g = defaultdict(list)
    for key, w in rows: g[key].append(w)
    d = [abs(a - b) for v in g.values() for i, a in enumerate(v) for b in v[i + 1:]]
    return sum(x > .001 for x in d), sum(.001 < x < .101 for x in d)
def rows(depot): return [(tuple(depot[i] if c == 'depot' else r[c] for c in cols), float(r[W])) for i, r in enumerate(R)]
D = [r['depot'] for r in R]
print('columns that must match:', cols, '| in the file:', count(rows(D)))
random.seed(22); out = []
for _ in range(200):
    random.shuffle(D); out.append(count(rows(D)))
for k, name in enumerate(('any weight apart', '0.1 kg apart')):
    v = sorted(o[k] for o in out); print(f"{name}: median {st.median(v)}, from {v[0]} to {v[-1]}")
