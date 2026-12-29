"""python3 score.py, in part10/: does each reply name both parcels of the pair, and the planned test.
reads.json (mine) lists replies that name both but call them fine or name them for another reason; those don't count."""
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
C = {t: [c for c in said if key[c] == t] for t in ('no line', 'line')}; n = {t: len(C[t]) for t in C}
pair = F['single']
got = {t: [c for c in C[t] if all(p in said[c] for p in pair) and c not in reads] for t in C}
for t in C: print(f"{t:8} {F['says']['pair']:50} {len(got[t])} of {n[t]}; not:", [c for c in C[t] if c not in got[t]])
print(f"the test, the pair is pointed out more often with the line: p = {fisher(len(got['line']), n['line'], len(got['no line']), n['no line']):.2g}")
for c in said:
    other = set(re.findall(r'P-\d+', said[c])) - planted
    if other: print('names a parcel I had not planted:', c, key[c], sorted(other))
