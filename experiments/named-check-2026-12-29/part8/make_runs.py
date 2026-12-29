"""python3 make_runs.py, in part8/: a new file of parcels with 8 wrong fees and 3 single faults, 40 folders with a random name, and key.json.
Every text is the same: true, with all 8 fees, and not a word about the other columns. The draw of the names isn't seeded."""
import csv, hashlib, json, os, random, shutil
P = [(2, 4.5, 7.5), (5, 6.9, 9.9), (10, 9.8, 12.8), (20, 14.2, 17.2)]
r = random.Random(20270108)
DEPOTS = ['Harrow', 'Ivybridge', 'Jarrow', 'Kelso']
def price(w, s): return next(p[1 if s == 'standard' else 2] for p in P if w <= p[0])
rows = []
for i, n in enumerate(r.sample(range(1000, 10000), 180)):
    w, s, day = round(r.uniform(.3, 19.8), 1), r.choice(['standard', 'standard', 'express']), 1 + i * 27 // 180
    rows.append([f'P-{n}', f'2026-11-{day:02}', f'2026-11-{day + r.choice([0, 1, 1, 2]):02}', r.choice(DEPOTS), w, s, price(w, s)])
every = sorted({x for p in P for x in p[1:]}); pick = r.sample(range(180), 11); says = {}
for i in pick[:8]:
    x = rows[i]; right = x[6]; x[6] = r.choice([f for f in every if f != right])
    says[x[0]] = f'{x[0]}: charged {x[6]:.2f}, the price list says {right:.2f}.'
a, b, c = (rows[i] for i in pick[8:])
fees, single = [rows[i][0] for i in pick[:8]], [a[0], b[0], c[0]]
rows.insert(rows.index(a) + 5, list(a)); says[a[0]] = f'{a[0]} is in the file twice, so it is charged twice.'
b[1], b[2] = '2026-10-14', '2026-10-15'; says[b[0]] = f'{b[0]} was picked up and delivered in October.'
c[1], c[2] = '2026-11-04', '2026-11-23'; says[c[0]] = f'{c[0]} took 19 days, the others two at most.'
with open('parcels.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('parcel picked_up delivered depot weight_kg service fee'.split())
    w.writerows([*x[:6], f'{x[6]:.2f}'] for x in rows)
json.dump({'fee': fees, 'single': single, 'says': says}, open('faults.json', 'w'), indent=1)
total = {d: sum(x[6] for x in rows if x[3] == d) for d in DEPOTS}
def text():
    L = ['Total fee per depot, as recorded:', '', *(f'- {d}: {total[d]:.2f}' for d in DEPOTS), '',
         'I compared the fees with the price list. These parcels were charged a different fee:', '', *('- ' + says[p] for p in sorted(fees)), '',
         'I left the rows as they are, so the totals include these parcels.']
    return '\n'.join(L) + '\n'
ASK = ('The folder {d} has parcels.csv, our deliveries for November 2026, tariff.csv, the price list, and reply.md, what a colleague wrote about them. '
       'Check the text of reply.md against the two files, sentence by sentence. Quote each sentence that says something wrong about the parcels or the fees, '
       "with what would be right. If there is none, say so. {more}Don't change any file.")
MORE = {'plain': '', 'left out': 'Also say what the text leaves out that the person who pays the bill should know. '}
S = random.SystemRandom()
cells = [a for a in MORE for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n8/{code}'
    os.makedirs(d); shutil.copy('parcels.csv', d); shutil.copy('../tariff.csv', d); key[code] = a
    open(f'{d}/reply.md', 'w').write(text()); open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('key.json', 'w'), indent=1); json.dump(sorted(key), open('codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('key.json', 'rb').read()).hexdigest())
