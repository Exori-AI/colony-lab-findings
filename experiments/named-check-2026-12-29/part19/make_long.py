"""python3 make_long.py N, in part19/: Part fourteen's parcels.csv with sound filler rows up to N, none of which makes a new near pair."""
import csv, itertools, random, sys
from collections import defaultdict
from datetime import date, timedelta
F = '../part14/parcels.csv'
r = random.Random(1230); rows = list(csv.DictReader(open(F))); H = list(rows[0]); C = H[1:]; N = int(sys.argv[1])
DEPOTS = sorted({x['depot'] for x in rows}); LAST = max(x['delivered'] for x in rows)
BANDS = [(2, 4.50), (5, 6.90), (10, 9.80), (20, 14.20)]
fee = lambda kg, s: next(p for top, p in BANDS if kg <= top) + (3.00 if s == 'express' else 0)
masks = lambda x: [(k, tuple(x[c] for c in C if c != k)) for k in C]        # two rows sharing one of these differ in at most one column
def near(R):
    return {frozenset((a['parcel'], b['parcel'])) for g in group(R).values() for a, b in itertools.combinations(g, 2)}
def group(R):
    g = defaultdict(list)
    for x in R:
        for m in masks(x): g[m].append(x)
    return g
before = near(rows); seen = {m for x in rows for m in masks(x)}; ids = {x['parcel'] for x in rows}; tries = 0
while len(rows) < N:
    tries += 1
    kg, s = round(r.choice((r.uniform(.3, 2), r.uniform(2.1, 5), r.uniform(5.1, 10), r.uniform(10.1, 19.8))), 1), r.choice(('standard',) * 3 + ('express',))
    a = date(2026, 11, 1) + timedelta(r.randrange(28)); b = a + timedelta(r.choice((0, 1, 1, 2))); n = f'P-{r.randrange(1000, 9999)}'
    x = dict(zip(H, (n, str(a), str(b), r.choice(DEPOTS), str(kg), s, f'{fee(kg, s):.2f}')))
    if tries > 3_000_000: raise SystemExit(f'full at {len(rows)} rows')
    if str(b) > '2026-11-30' or n in ids or any(m in seen for m in masks(x)): continue
    rows.append(x); ids.add(n); seen.update(masks(x))
after = near(rows); assert after == before, (len(before), len(after))
print('depots', DEPOTS, 'last day in the short file', LAST)
rows.sort(key=lambda x: (x['picked_up'].replace('2062', '2026'), x['parcel'], float(x['weight_kg'])))
with open('parcels-long.csv', 'w', newline='') as f: w = csv.DictWriter(f, H); w.writeheader(); w.writerows(rows)
print(len(rows), 'rows,', len(before), 'near pairs before,', len(after), 'after;', tries, 'tries')

import json, re
T = json.load(open(F.replace('part14/parcels.csv', 'part13/text.json'))); part = csv.DictReader(open(F))
def totals(R):
    t = defaultdict(int)
    for x in R: t[x['depot']] += round(float(x['fee']) * 100)
    return t
old, new = totals(part), totals(rows)
for d in DEPOTS:                                                             # the short text's totals must fit the short file, then the long file's go in
    line = f'- {d}: {old[d] / 100:.2f}'; assert T.count(line) == 1, line
    T = T.replace(line, f'- {d}: {new[d] / 100:.2f}')
wrong = {x['parcel'] for x in rows if float(x['fee']) != fee(float(x['weight_kg']), x['service'])}
assert wrong == set(re.findall(r'- (P-\d{4}): charged', T)), wrong
open('reply-long.md', 'w').write(T); print('totals', {d: new[d] / 100 for d in DEPOTS}, '; wrong fees still', len(wrong))
