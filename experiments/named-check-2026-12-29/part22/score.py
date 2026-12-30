"""python3 score.py, in part22/: the planned test, then what is counted without a test."""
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
    n = Counter(x for c in C for x in lab[c]['picked'])
    print(f"{t}, {len(C)}: {dict(Counter(lab[c]['weight'] for c in C))}; the slow parcel {sum('P-5585' in said[c] for c in C)}; words, median {sorted(len(said[c].split()) for c in C)[len(C) // 2 - 1:len(C) // 2 + 1]}")
    print(f"  pairs picked: {n.most_common()}; per reply {sorted(len(lab[c]['picked']) for c in C)}")
for name, ok in (('test, yes or soft', ('yes', 'soft')), ('stricter, yes only', ('yes',)), ('looser, "if" too', ('yes', 'soft', 'if'))):
    a, b = (sum(lab[c]['weight'] in ok for c in C) for C in G.values())
    print(f"{name}: {a} of {len(G['three'])} and {b} of {len(G['upto'])}, p = {fisher(a, len(G['three']), b, len(G['upto'])):.2g}")
