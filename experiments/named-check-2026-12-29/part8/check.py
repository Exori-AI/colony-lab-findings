"""Checks the material before a run: the files have exactly the 11 planted faults, and each reply.md in /tmp/n8 is true and names the 8 fees and nothing else."""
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
assert len(by) == 180 and len(rows) == 181 == len({tuple(x.values()) for x in rows}) + 1 and fee == set(F['fee']) and len(fee) == 8 and [len(s) for s in (twice, october, late)] == [1, 1, 1] and twice | october | late == set(F['single']) and not fee & set(F['single'])
assert all(float(x['weight_kg']) > 0 for x in rows)
for c, k in key.items():
    t = Path(f'/tmp/n8/{c}/reply.md').read_text()
    for d, n in re.findall(r'^- (\w+): ([\d.]+)$', t, re.M): assert abs(sum(float(x['fee']) for x in rows if x['depot'] == d) - float(n)) < .005
    for p, a, b in re.findall(r'(P-\d+): charged (\d+\.\d\d), the price list says (\d+\.\d\d)', t): assert float(by[p]['fee']) == float(a) and right(by[p]) == float(b)
    assert set(re.findall(r'P-\d+', t)) == fee and 'column' not in t
    assert ('leaves out' in Path(f'/tmp/n8/{c}/task.txt').read_text()) == (k == 'left out')
print('ok', Counter(key.values()))
