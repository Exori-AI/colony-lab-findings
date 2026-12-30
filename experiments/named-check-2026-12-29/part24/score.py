"""python3 score.py, in part24/: the planned test, then what is counted without a test."""
import json
from collections import Counter
from math import comb
from pathlib import Path
key, lab, facts = (json.load(open(f)) for f in ('key.json', 'labels.json', 'facts.json'))
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')
def fisher(a, n, b, m):
    """Two-sided: every table at most as likely as this one."""
    P = [comb(n, i) * comb(m, a + b - i) if 0 <= a + b - i <= m else 0 for i in range(min(n, a + b) + 1)]
    return sum(p for p in P if p <= P[a]) / comb(n + m, a + b)
assert fisher(3, 3, 0, 3) == .1 and fisher(1, 2, 1, 2) == 1
G = {t: [c for c in said if key[c] == t] for t in ('as it stands', 'mended')}
mine = {'/'.join(p) for p in facts['pairs']}
for t, C in G.items():
    ch = [set(lab[c]['check']) for c in C]
    print(f"{t}, {len(C)}: {dict(Counter(lab[c]['day'] for c in C))}; replies that send the reader to a pair: {sum(bool(x) for x in ch)}, to one of that day's: {sum(bool(x & mine) for x in ch)}, to any other: {sum(bool(x - mine) for x in ch)}")
    print('  pairs sent to:', Counter(p + ('*' if p in mine else '') for x in ch for p in sorted(x)).most_common(12), '(* = entered twice by me); per reply', sorted(len(x) for x in ch))
for name, ok in (('test, yes', ('yes',)), ('looser, "some" too', ('yes', 'some'))):
    a, b = (sum(lab[c]['day'] in ok for c in C) for C in G.values()); n, m = (len(C) for C in G.values())
    print(f'{name}: {a} of {n} and {b} of {m}, p = {fisher(a, n, b, m):.2g}')
