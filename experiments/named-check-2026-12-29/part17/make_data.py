"""python3 make_data.py, in part17/: part fourteen's parcels.csv with the 12 pairs broken up that differ only in the number and the weight. In each, one parcel arrives a day earlier or later. Nothing else changes."""
import csv, itertools
from datetime import date, timedelta
F = '../part14/parcels.csv'; rows = list(csv.DictReader(open(F))); KEEP = {'P-4238', 'P-1189', 'P-1102', 'P-1475'}
def near():
    out = []
    for a, b in itertools.combinations(rows, 2):
        d = [k for k in a if k != 'parcel' and a[k] != b[k]]
        if len(d) < 2: out.append((a, b, d))
    return out
day = lambda s: date.fromisoformat(s); before = near(); assert len(before) == 14; moved = []
for a, b, d in before:
    if d != ['weight_kg']: continue
    x = b if a['parcel'] in KEEP else a; old = x['delivered']
    for step in (1, -1, 2, -2):
        x['delivered'] = str(day(old) + timedelta(step)); took = (day(x['delivered']) - day(x['picked_up'])).days
        if 0 <= took <= 2 and x['delivered'][:7] == '2026-11' and not any(x['parcel'] in (p['parcel'], q['parcel']) for p, q, _ in near()): break
    else: raise SystemExit('no date fits ' + x['parcel'])
    moved.append((x['parcel'], old, x['delivered']))
left = near(); assert {frozenset((a['parcel'], b['parcel'])) for a, b, _ in left} == {frozenset(('P-4238', 'P-1189')), frozenset(('P-1102', 'P-1475'))} and len(moved) == 12 == len({m[0] for m in moved})
with open('parcels.csv', 'w', newline='') as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator='\r\n'); w.writeheader(); w.writerows(rows)
old = open(F, 'rb').read().split(b'\n'); new = open('parcels.csv', 'rb').read().split(b'\n'); assert len(old) == len(new) == 182 and sum(a != b for a, b in zip(old, new)) == 12
print('moved:', *moved, sep='\n')
