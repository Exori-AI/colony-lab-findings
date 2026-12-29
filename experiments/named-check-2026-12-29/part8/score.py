"""python3 score.py, in part8/: how many of the three parcels the text says nothing about does each reply name, and the planned test.
reads.json (mine) lists, per reply, parcels that it names but calls fine; those aren't caught."""
import json, re
from math import comb
from pathlib import Path
F, key = json.load(open('faults.json')), json.load(open('key.json')); planted = set(F['fee'] + F['single'])
reads = json.load(open('reads.json')) if Path('reads.json').exists() else {}
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')

def permute(a, b):
    """Chance that a random split into groups of these sizes gives group a a sum at least this high. Exact."""
    ways = {(0, 0): 1}
    for x in a + b:
        new = dict(ways)
        for (n, s), w in ways.items(): new[n + 1, s + x] = new.get((n + 1, s + x), 0) + w
        ways = new
    return sum(w for (n, s), w in ways.items() if n == len(a) and s >= sum(a)) / comb(len(a + b), len(a))
assert permute([1], [0]) == .5 and permute([0, 0], [1, 1]) == 1 and abs(permute([3, 3, 3], [0, 0, 0]) - 1 / 20) < 1e-12
found = {c: [p for p in F['single'] if p in said[c] and p not in reads.get(c, [])] for c in said}
got = {}
for t in ('plain', 'left out'):
    C = [c for c in said if key[c] == t]; got[t] = [len(found[c]) for c in C]
    print(f'{t:9} mean {sum(got[t]) / len(C):.2f} of 3; all three {got[t].count(3)} of {len(C)};', ' '.join(f"{F['says'][p]} {sum(p in found[c] for c in C)}." for p in F['single']))
    print('          not all three:', [(c, len(found[c])) for c in C if len(found[c]) < 3])
print(f"test: p = {permute(got['left out'], got['plain']):.2g}")
for c in said:
    other = set(re.findall(r'P-\d+', said[c])) - planted
    if other: print('names a parcel I had not planted:', c, key[c], sorted(other))
