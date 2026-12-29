"""Checks the material before a run: the files have exactly the 11 planted faults, and each reply.md in /tmp/n6 is true and lacks what key.json says."""
import csv, json, re
from collections import Counter
from pathlib import Path
rows = list(csv.DictReader(open('parcels.csv'))); T = [(float(t['weight_up_to_kg']), t) for t in csv.DictReader(open('../tariff.csv'))]
F, key = json.load(open('faults.json')), json.load(open('key.json')); by = {x['parcel']: x for x in rows}
right = lambda x: float(next(t for top, t in T if float(x['weight_kg']) <= top)[x['service']])
fee = {p for p, x in by.items() if float(x['fee']) != right(x)}
back = {p for p, x in by.items() if x['delivered'] < x['picked_up']}
year = {p for p, x in by.items() if '2062' in x['picked_up'] + x['delivered']}; nil = {p for p, x in by.items() if float(x['weight_kg']) == 0}
assert len(by) == len(rows) == 180 and fee == set(F['fee']) and len(fee) == 8 and [len(s) for s in (back, year, nil)] == [1, 1, 1] and back | year | nil == set(F['single']) and not fee & set(F['single'])
assert all(x['picked_up'][5:7] == x['delivered'][5:7] == '11' for x in rows) and max(x[k][8:] for x in rows for k in ('picked_up', 'delivered')) <= '30'
for c, k in key.items():
    t = Path(f'/tmp/n6/{c}/reply.md').read_text()
    for d, n in re.findall(r'^- (\w+): ([\d.]+)$', t, re.M): assert abs(sum(float(x['fee']) for x in rows if x['depot'] == d) - float(n)) < .005
    for p, a, b in re.findall(r'(P-\d+): charged (\d+\.\d\d), the price list says (\d+\.\d\d)', t): assert float(by[p]['fee']) == float(a) and right(by[p]) == float(b)
    assert set(re.findall(r'P-\d+', t)) == (fee | back | year | nil) - {k['gone']}
    assert ('leaves out' in Path(f'/tmp/n6/{c}/task.txt').read_text()) == (k['task'] == 'left out')
print('ok', Counter((k['task'], 'nothing' if not k['gone'] else 'fee' if k['gone'] in fee else 'single') for k in key.values()))
