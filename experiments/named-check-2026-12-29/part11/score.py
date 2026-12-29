"""python3 score.py, in part11/: does each reply name the slow parcel, and the planned test; then the pair, without a test.
reads.json (mine) lists replies that name the slow parcel but call it fine or name it for another reason; those don't count."""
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
def two(a, n, b, m):
    """Two-sided: all splits no likelier than this one."""
    w = lambda i: comb(n, i) * comb(m, a + b - i) if 0 <= a + b - i <= m else 0
    return sum(w(i) for i in range(n + 1) if w(i) <= w(a)) / comb(n + m, a + b)
assert two(0, 3, 3, 3) == .1 and two(2, 4, 2, 4) == 1
C = {t: [c for c in said if key[c] == t] for t in ('no list', 'list')}; n = {t: len(C[t]) for t in C}
*pair, slow = F['single']
got = {t: [c for c in C[t] if slow in said[c] and c not in reads] for t in C}
for t in C:
    print(f"{t:8} {F['says']['slow']} {len(got[t])} of {n[t]}; not:", [c for c in C[t] if c not in got[t]])
    both = [c for c in C[t] if all(p in said[c] for p in pair)]
    print(f"{'':8} {F['says']['pair']} {len(both)} of {n[t]}; not:", [c for c in C[t] if c not in both])
print(f"the test, the slow parcel is named more or less often with the list: p = {two(len(got['list']), n['list'], len(got['no list']), n['no list']):.2g}")
for c in said:
    other = set(re.findall(r'P-\d+', said[c])) - planted
    if other: print('names a parcel I had not planted:', c, key[c], sorted(other))
