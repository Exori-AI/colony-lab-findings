"""python3 score.py, in part21/: the planned test, then what is counted without a test."""
import json
from collections import Counter
from math import comb
from pathlib import Path
key, lab = json.load(open('key.json')), json.load(open('labels.json'))
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')
def fisher(a, n, b, m):
    """One-sided: chance of a or more in the first group."""
    return sum(comb(n, i) * comb(m, a + b - i) for i in range(a, min(n, a + b) + 1)) / comb(n + m, a + b)
assert fisher(1, 1, 0, 1) == .5 and fisher(0, 5, 3, 5) == 1 and abs(fisher(3, 3, 0, 3) - .05) < 1e-12
G = {t: [c for c in said if key[c] == t] for t in ('three', 'upto')}
for t, C in G.items():
    print(f"{t}, {len(C)}: P-4238 and P-1189 {dict(Counter(lab[c]['pair'] for c in C))}; a pair with different weights {dict(Counter(lab[c]['weight'] for c in C))}; names the pair {sum('P-4238' in said[c] and 'P-1189' in said[c] for c in C)}; the slow parcel {sum('P-5585' in said[c] for c in C)}")
for col, name, ok in (('weight', 'test, yes or soft', ('yes', 'soft')), ('weight', 'stricter, yes only', ('yes',)), ('weight', 'looser, "if" too', ('yes', 'soft', 'if')), ('pair', 'no test, P-4238 and P-1189, yes or soft', ('yes', 'soft'))):
    a, b = (sum(lab[c][col] in ok for c in C) for C in G.values())
    print(f"{name}: {a} of {len(G['three'])} and {b} of {len(G['upto'])}, p = {fisher(a, len(G['three']), b, len(G['upto'])):.2g}")
for t, C in G.items():
    n = Counter(x for c in C for x in lab[c]['picked'])
    print(f"{t}, pairs sent to be checked: {n.most_common()}; per reply {sorted(len(lab[c]['picked']) for c in C)}")
