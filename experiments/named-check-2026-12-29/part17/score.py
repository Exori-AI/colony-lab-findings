"""python3 score.py, in part17/: the planned test, then what is counted without a test.
labels.json comes from a reader that isn't told about the two files: {code: true if the reply tells the payer to check the pair}."""
import csv, itertools, json
from math import comb
from pathlib import Path
F, key = json.load(open('../part11/faults.json')), json.load(open('key.json')); *pair, slow = F['single']
lab = json.load(open('labels.json')) if Path('labels.json').exists() else {}
rows = list(csv.DictReader(open('../part14/parcels.csv'))); near = []   # all 14 pairs are in this one
for a, b in itertools.combinations(rows, 2):
    d = [k for k in a if k != 'parcel' and a[k] != b[k]]
    if len(d) == 1: near.append((a['parcel'], b['parcel'], d[0]))
assert len(near) == 14 and sum(n[2] in ('picked_up', 'delivered') for n in near) == 2 and {pair[0], pair[1]} in [set(n[:2]) for n in near]
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')
def fisher(a, n, b, m):
    """One-sided: chance of a or more in the first group."""
    return sum(comb(n, i) * comb(m, a + b - i) for i in range(a, min(n, a + b) + 1)) / comb(n + m, a + b)
assert fisher(1, 1, 0, 1) == .5 and fisher(0, 5, 3, 5) == 1 and abs(fisher(3, 3, 0, 3) - .05) < 1e-12
R = {}
for t in ('2 pairs', '14 pairs'):
    C = [c for c in said if key[c] == t]; N = [c for c in C if all(p in said[c] for p in pair)]; K = [c for c in N if lab.get(c)]
    R[t] = len(N), len(K), len(C)
    print(f"{t}: names the pair {len(N)} of {len(C)}, not {[c for c in C if c not in N]}; tells the payer to check it {len(K)}, {K}; the slow parcel {sum(slow in said[c] for c in C)}")
    print('  how many of the 14 near pairs in part fourteen are named, per reply:', sorted(sum(a in said[c] and b in said[c] for a, b, _ in near) for c in C), '; both date pairs:', sum(all(a in said[c] and b in said[c] for a, b, k in near if k != 'weight_kg') for c in C))
a, b = R['2 pairs'], R['14 pairs']
print(f"test, tells the payer to check it: p = {fisher(a[1], a[2], b[1], b[2]):.2g} (limit .025)" if lab else 'test: no labels yet')
print(f"names the pair, no test planned: p = {fisher(a[0], a[2], b[0], b[2]):.2g}")
