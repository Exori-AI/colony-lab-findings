"""python3 score.py, in part9/: does each reply name the parcel of 0.0 kg (on the list) and the one that took 21 days (not on it), and the two planned tests.
reads.json (mine) lists, per reply, parcels that it names but calls fine; those aren't caught."""
import json, re
from math import comb
from pathlib import Path
F, key = json.load(open('faults.json')), json.load(open('key.json')); planted = set(F['fee'] + F['single'])
reads = json.load(open('reads.json')) if Path('reads.json').exists() else {}
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')
def fisher(a, n, b, m):
    """One-sided: chance of a or more in the first group."""
    return sum(comb(n, i) * comb(m, a + b - i) for i in range(a, min(n, a + b) + 1)) / comb(n + m, a + b)
assert fisher(1, 1, 0, 1) == .5 and fisher(0, 5, 3, 5) == 1 and abs(fisher(3, 3, 0, 3) - .05) < 1e-12
C = {t: [c for c in said if key[c] == t] for t in ('no list', 'list')}; n = {t: len(C[t]) for t in C}
got = {(t, p): [c for c in C[t] if p in said[c] and p not in reads.get(c, [])] for t in C for p in F['single']}
for t in C:
    for p in F['single']: print(f"{t:8} {F['says'][p]:50} {len(got[t, p])} of {n[t]}; not:", [c for c in C[t] if c not in got[t, p]])
zero, slow = F['single']
print(f"test 1, the listed one is named more often with the list: p = {fisher(len(got['list', zero]), n['list'], len(got['no list', zero]), n['no list']):.2g}")
print(f"test 2, the one not listed is named less often with the list: p = {fisher(len(got['no list', slow]), n['no list'], len(got['list', slow]), n['list']):.2g}")
for c in said:
    other = set(re.findall(r'P-\d+', said[c])) - planted
    if other: print('names a parcel I had not planted:', c, key[c], sorted(other))
