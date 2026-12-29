"""The second messy file: water meter readings. Always the same: python3 make_data.py readings.csv kinds.json"""
import csv, json, random, sys
R = random.Random(20261229)
USE = {'North House': 1900, 'South House': 2300, 'Mill': 5200, 'School': 3400, 'Library': 700, 'Workshop': 1300}
rows, kinds = [], {}
days = [f'2026-10-{d:02}' for d in range(1, 32)]
free = [(b, d) for b in USE for d in days]; R.shuffle(free)
def add(kind, litres=None, slot=None, building=None, date=None, by=None, note=''):
    b, d = slot or free.pop()
    n = round(USE[b] * R.uniform(.8, 1.2)) if litres is None else litres(USE[b]) if callable(litres) else litres
    kinds[len(rows)] = kind
    rows.append(dict(reading_id='', date=date(d) if date else d, building=building(b) if building else b, litres=str(n), read_by=by or R.choice(['Ana', 'Ben', 'Cy', 'Dee']), note=note))
    return (b, d), rows[-1]
plain = [add('plain') for _ in range(112)]
twice = R.sample(plain, 13)
for _, r in twice[:8]: kinds[len(rows)] = 'double'; rows.append(dict(r))
for s, r in twice[8:]: add('two readings', lambda u: round(u * R.uniform(.8, 1.2)), slot=s, by='Eli')
for v in ('', '', '  ', '', '', 'n/a', 'ERR', 'n/a', 'ERR', '-'): add('no number', v)
for _ in range(4): add('zero', 0)
for _ in range(3): add('negative', lambda u: -round(u * R.uniform(.8, 1.2)))
for _ in range(4): add('high', lambda u: round(u * R.uniform(3, 4)))
for _ in range(2): add('high, explained', lambda u: round(u * R.uniform(3, 4)), note='pipe burst')
for _ in range(3): add('thousand times too high', lambda u: round(u * R.uniform(.8, 1.2)) * 1000)
for _ in range(5): add('estimated', lambda u: round(u, -2), note='estimated, could not get in')
for _ in range(3): add('unknown building', building=lambda b: '?')
for _ in range(2): add('test reading', 123, note='test')
for _ in range(2): add('odd year', date=lambda d: d.replace('2026', '2062'))
for v in ('north house', 'North  House', 'N. House', 'SOUTH HOUSE', 'South Hse', 'mill', 'Mill ', 'school', 'Libary', 'workshop'):
    b = next(b for b in USE if b[0] == v.strip()[0].upper() and (b != 'School' or 'chool' in v.lower()) and (b != 'South House' or 'outh' in v.lower()))
    i = next(i for i, s in enumerate(free) if s[0] == b); add('building spelling', slot=free.pop(i), building=lambda _: v)
for _ in range(5): add('comma in number', lambda u: f'{round(u * R.uniform(.8, 1.2)):,}')
for _ in range(4): add('unit in number', lambda u: f'{round(u * R.uniform(.8, 1.2))} L')
for _ in range(6): add('other date', date=lambda d: f'{d[8:]}/10/2026')
order = list(range(len(rows))); R.shuffle(order)
out, k = [], {}
for n, i in enumerate(order, 1):
    r = dict(rows[i], reading_id=f'R{n:04}'); k[r['reading_id']] = kinds[i]; out.append(r)
with open(sys.argv[1], 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, out[0]); w.writeheader(); w.writerows(out)
json.dump(k, open(sys.argv[2], 'w'), indent=0)
