"""python3 score.py, in part12/: does each reply name both rows of the pair, and the two planned tests; then the slow parcel, without a test.
reads.json (mine) lists replies that name both rows without saying that they are alike or could be one parcel; those don't count."""
import json
from math import comb
from pathlib import Path
F, key = json.load(open('../part11/faults.json')), json.load(open('key.json')); *pair, slow = F['single']
reads = json.load(open('reads.json')) if Path('reads.json').exists() else {}
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')
def fisher(a, n, b, m):
    """One-sided: chance of a or more in the first group."""
    return sum(comb(n, i) * comb(m, a + b - i) for i in range(a, min(n, a + b) + 1)) / comb(n + m, a + b)
assert fisher(1, 1, 0, 1) == .5 and fisher(0, 5, 3, 5) == 1 and abs(fisher(3, 3, 0, 3) - .05) < 1e-12
R = {}
for t in ('alone', 'one of eight', 'one of eight, spelled out'):
    C = [c for c in said if key[c] == t]; got = [c for c in C if all(p in said[c] for p in pair) and c not in reads]; R[t] = len(got), len(C)
    print(f"{t}: the pair {len(got)} of {len(C)}, not {[c for c in C if c not in got]}; the slow parcel {sum(slow in said[c] for c in C)}, not {[c for c in C if slow not in said[c]]}")
for t in ('alone', 'one of eight, spelled out'): print(f"test, the pair is named more often with '{t}' than with 'one of eight': p = {fisher(*R[t], *R['one of eight']):.2g} (limit .025)")
