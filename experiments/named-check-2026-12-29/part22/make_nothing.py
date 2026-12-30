"""python3 make_nothing.py, in part22/: part nineteen's long file without the rows that made a pair odd, and the text with its totals."""
import csv, itertools, re
from collections import Counter, defaultdict
from pathlib import Path
E = Path('..'); R = list(csv.DictReader(open(E / 'part19/parcels-long.csv'))); H = list(R[0]); C = H[1:]
OUT = {'P-1189', 'P-1475', 'P-6322'}                 # one half of each pair with a date, and of the pair with a wrong fee
def pairs(rows):
    g = defaultdict(list)
    for x in rows:
        for k in C: g[k, tuple(x[c] for c in C if c != k)].append(x)
    return {(k, tuple(sorted((a['parcel'], b['parcel'])))) for (k, _), v in g.items() for a, b in itertools.combinations(v, 2)}
def totals(rows):
    t = defaultdict(int)
    for x in rows: t[x['depot']] += round(float(x['fee']) * 100)
    return t
N = [x for x in R if x['parcel'] not in OUT]; assert len(N) == len(R) - 3
T = (E / 'part19/reply-long.md').read_text(); old, new = totals(R), totals(N)
assert not OUT & set(re.findall(r'P-\d{4}', T))
for d in sorted(old):
    line = f'- {d}: {old[d] / 100:.2f}'; assert T.count(line) == 1, line
    T = T.replace(line, f'- {d}: {new[d] / 100:.2f}')
with open('parcels-nothing.csv', 'w', newline='') as f: w = csv.DictWriter(f, H); w.writeheader(); w.writerows(N)
open('reply-nothing.md', 'w').write(T)
print(len(R), dict(Counter(k for k, _ in pairs(R)))); print(len(N), dict(Counter(k for k, _ in pairs(N))))
for k, p in sorted(pairs(N)):
    w = [next(float(x['weight_kg']) for x in N if x['parcel'] == q) for q in p]; print(k, *p, w, round(abs(w[0] - w[1]), 1))
print({d: (old[d] / 100, new[d] / 100) for d in sorted(old)})
