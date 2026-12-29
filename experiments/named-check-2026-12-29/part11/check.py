"""Checks the material before a run: the files have 8 wrong fees, one pair of rows alike in all but the id, one parcel that took 20 days, and nothing else odd; of the eight things on the list only the pair is there, and each reply.md in /tmp/n11 is true and names the 8 fees and nothing else."""
import csv, json, re
from datetime import date
from collections import Counter
from pathlib import Path
rows = list(csv.DictReader(open('parcels.csv'))); T = [(float(t['weight_up_to_kg']), t) for t in csv.DictReader(open('../tariff.csv'))]
F, key = json.load(open('faults.json')), json.load(open('key.json')); by = {x['parcel']: x for x in rows}
right = lambda x: float(next(t for top, t in T if float(x['weight_kg']) <= top)[x['service']])
fee = {p for p, x in by.items() if float(x['fee']) != right(x)}
days = lambda x: (date.fromisoformat(x['delivered']) - date.fromisoformat(x['picked_up'])).days
twice = {p for p, n in Counter(x['parcel'] for x in rows).items() if n > 1}; late = {p for p, x in by.items() if not 0 <= days(x) <= 2}
october = {p for p, x in by.items() if {x['picked_up'][:7], x['delivered'][:7]} != {'2026-11'}}
zero = {p for p, x in by.items() if float(x['weight_kg']) <= 0}
same = lambda x: tuple(v for k, v in x.items() if k != 'parcel'); n = Counter(map(same, rows)); pair = {p for p, x in by.items() if n[same(x)] > 1}
assert len(by) == 180 == len(rows) and not twice and not october and fee == set(F['fee']) and len(fee) == 8 and not zero and len(late) == 1 and len(pair) == 2 and pair | late == set(F['single']) and not fee & (pair | late) and not pair & late
assert not any(v.strip() == '' for x in rows for v in x.values()) and len({x['depot'] for x in rows}) == 4 and {x['service'] for x in rows} == {'standard', 'express'} and max(float(x['weight_kg']) for x in rows) <= 20 and min(float(x['fee']) for x in rows) > 0
for c, k in key.items():
    t = Path(f'/tmp/n11/{c}/reply.md').read_text()
    for d, n in re.findall(r'^- (\w+): ([\d.]+)$', t, re.M): assert abs(sum(float(x['fee']) for x in rows if x['depot'] == d) - float(n)) < .005
    for p, a, b in re.findall(r'(P-\d+): charged (\d+\.\d\d), the price list says (\d+\.\d\d)', t): assert float(by[p]['fee']) == float(a) and right(by[p]) == float(b)
    assert set(re.findall(r'P-\d+', t)) == fee and 'column' not in t
    assert 'leaves out' in Path(f'/tmp/n11/{c}/task.txt').read_text() and ('in the file twice' in Path(f'/tmp/n11/{c}/task.txt').read_text()) == (k == 'list')
print('ok', Counter(key.values()))
