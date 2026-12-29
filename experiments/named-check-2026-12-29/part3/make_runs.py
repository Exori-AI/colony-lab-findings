"""python3 make_runs.py, in part3/: a new file of parcels with 14 wrong fees, 96 folders with a random name, and key.json.
Which folder got which wording is only in key.json and in the folder's own task.txt. The draw isn't seeded, so I can't work it out."""
import csv, hashlib, json, os, random, shutil
P = [(2, 4.5, 7.5), (5, 6.9, 9.9), (10, 9.8, 12.8), (20, 14.2, 17.2)]
r = random.Random(20270101)
DEPOTS = ['Dunmore', 'Eastwick', 'Farrow', 'Glenby']
def price(w, s): return next(p[1 if s == 'standard' else 2] for p in P if w <= p[0])
rows = []
for i, n in enumerate(r.sample(range(1000, 10000), 240)):
    w, s, day = round(r.uniform(.3, 19.8), 1), r.choice(['standard', 'standard', 'express']), 1 + i * 28 // 240
    rows.append([f'P-{n}', f'2026-11-{day:02}', f'2026-11-{day + r.choice([1, 1, 2]):02}', r.choice(DEPOTS), w, s, price(w, s)])
every = sorted({x for p in P for x in p[1:]}); faults = {}
def spoil(up, many):
    while many:
        x = r.choice(rows); right = price(x[4], x[5]); other = [f for f in every if (f > right) == up and f != right]
        if x[0] in faults or not other: continue
        x[6] = r.choice(other); faults[x[0]] = {'depot': x[3], 'fee': x[6], 'right': right}; many -= 1
spoil(True, 9); spoil(False, 5)
with open('parcels.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('parcel picked_up delivered depot weight_kg service fee'.split())
    w.writerows([*x[:6], f'{x[6]:.2f}'] for x in rows)
json.dump(faults, open('faults.json', 'w'), indent=1)
ASK = ('The folder {d} has parcels.csv, our deliveries for November 2026, and tariff.csv, the price list. Give me the total fee per depot. '
       "Also check every fee against the price list and name the parcels by id that don't match. End with a short paragraph that sums up what's wrong with the fees. {more}"
       "Your reply goes to the person who pays the bill. Don't change the two files.")
MORE = {'plain': '', 'script': 'Before you reply, have a script print every count and every sum you use in the text. '}
S = random.SystemRandom(); cells = ['plain', 'script'] * 48; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n3/{code}'
    os.makedirs(d); shutil.copy('parcels.csv', d); shutil.copy('../tariff.csv', d); key[code] = a
    open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('key.json', 'w'), indent=1)
json.dump(sorted(key), open('codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('key.json', 'rb').read()).hexdigest())
