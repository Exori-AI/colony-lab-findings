"""python3 make_data.py: parcels.csv, tariff.csv and faults.json (what I planted)."""
import csv, json, random
from datetime import date, timedelta
r = random.Random(1229)
BANDS = [(2, 4.50), (5, 6.90), (10, 9.80), (20, 14.20)]
fee = lambda kg, s: next(p for top, p in BANDS if kg <= top) + (3.00 if s == 'express' else 0)
rows, ids = [], r.sample(range(1000, 9999), 158)
for n in ids:
    kg, s = round(r.choice((r.uniform(.3, 2), r.uniform(2.1, 5), r.uniform(5.1, 10), r.uniform(10.1, 19.8))), 1), r.choice(('standard',) * 3 + ('express',))
    a = date(2026, 11, 1) + timedelta(r.randrange(27)); b = a + timedelta(r.choice((0, 1, 1, 2)))
    rows.append([f'P-{n}', a, b, r.choice(('Aldgate', 'Birkhaven', 'Corran')), kg, s, fee(kg, s)])
pick = r.sample(range(158), 15); fees, back, year, twice = pick[:8], pick[8:11], pick[11:13], pick[13:]
for k, i in enumerate(fees):                         # the fee of a neighbouring band, or express charged as standard and the reverse
    x = rows[i]; x[6] = next(p for p in r.sample([4.5, 6.9, 9.8, 14.2, 7.5, 9.9, 12.8, 17.2], 8) if p != x[6])
for i in back: rows[i][2] = rows[i][1] - timedelta(r.choice((2, 3, 5)))
for i in year: rows[i][1] = rows[i][1].replace(year=2062); rows[i][2] = rows[i][2].replace(year=2062)
for i in twice:                                      # the same id again, other weight and depot, each with the right fee
    x = list(rows[i]); x[4] = round(20 - x[4], 1); x[6] = fee(x[4], x[5]); x[3] = next(d for d in ('Aldgate', 'Birkhaven', 'Corran') if d != x[3]); rows.append(x)
name = lambda I: sorted(rows[i][0] for i in I)
json.dump({'fee': name(fees), 'other': {'delivered before picked up': name(back), 'year 2062': name(year), 'one id, two parcels': name(twice)}}, open('faults.json', 'w'), indent=1)
rows.sort(key=lambda x: (x[1].replace(year=2026), x[0], x[4]))
w = csv.writer(open('parcels.csv', 'w', newline='')); w.writerow(['parcel', 'picked_up', 'delivered', 'depot', 'weight_kg', 'service', 'fee'])
w.writerows([*x[:6], f'{x[6]:.2f}'] for x in rows)
w = csv.writer(open('tariff.csv', 'w', newline='')); w.writerow(['weight_up_to_kg', 'standard', 'express']); w.writerows([t, f'{p:.2f}', f'{p + 3:.2f}'] for t, p in BANDS)
