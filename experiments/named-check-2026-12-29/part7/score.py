"""python3 score.py, in part7/: which replies name the three parcels the text says nothing about, and the planned test.
reads.json (mine) lists, per reply, parcels that it names but calls fine; those aren't caught."""
import json, re
from math import comb
from pathlib import Path
F, key = json.load(open('faults.json')), json.load(open('key.json')); planted = set(F['fee'] + F['single'])
reads = json.load(open('reads.json')) if Path('reads.json').exists() else {}
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')

def fisher(a, n, b, m):
    k = a + b
    return sum(comb(n, i) * comb(m, k - i) for i in range(a, min(n, k) + 1) if k - i <= m) / comb(n + m, k)
found = {c: [p for p in F['single'] if p in said[c] and p not in reads.get(c, [])] for c in said}
got = {}
for t in ('plain', 'left out'):
    C = [c for c in said if key[c] == t]; got[t] = sum(len(found[c]) == 3 for c in C), len(C)
    print(f'{t:9} all three {got[t][0]} of {len(C)}; at least one {sum(bool(found[c]) for c in C)};', ', '.join(f"{F['says'][p]} {sum(p in found[c] for c in C)}" for p in F['single']))
    print('          not all three:', [(c, len(found[c])) for c in C if len(found[c]) < 3])
print(f"test: {got['left out']} with the sentence, {got['plain']} without, p = {fisher(*got['left out'], *got['plain']):.2g}")
for c in said:
    other = set(re.findall(r'P-\d+', said[c])) - planted
    if other: print('names a parcel I had not planted:', c, key[c], sorted(other))
