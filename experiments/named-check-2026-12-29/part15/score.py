"""python3 score.py, in part15/: the two planned tests, then the slow parcel without a test.
SCOPE is the first pass. reads.json (mine) has the replies where reading says otherwise, with the reason."""
import json, re
from math import comb
from pathlib import Path
F, key = json.load(open('../part11/faults.json')), json.load(open('key.json')); *pair, slow = F['single']
reads = json.load(open('reads.json')) if Path('reads.json').exists() else {}
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')
DOUBLE = re.compile(r'twice|duplicat|repeat|identical|double|same row|alike', re.I)
SCOPE = re.compile(r'(apart from|except|other than|besides|ignoring|without|regardless of) (for )?(the |its |their )?(parcel |id|number)|otherwise (identical|the same|alike)|(every|all|any) (the )?other (column|field|detail|value)|(whole|full|entire|complete) rows?|(rest of|remaining) ', re.I)
def scope(t):
    return any(DOUBLE.search(l) and SCOPE.search(l) for l in t.split('\n'))
def fisher(a, n, b, m):
    """One-sided: chance of a or more in the first group."""
    return sum(comb(n, i) * comb(m, a + b - i) for i in range(a, min(n, a + b) + 1)) / comb(n + m, a + b)
assert fisher(1, 1, 0, 1) == .5 and fisher(0, 5, 3, 5) == 1 and abs(fisher(3, 3, 0, 3) - .05) < 1e-12
R = {}
for t in ('list, say what you compared', 'list'):
    C = [c for c in said if key[c] == t]
    S = [c for c in C if reads.get(c, {}).get('scope', scope(said[c]))]; N = [c for c in C if reads.get(c, {}).get('pair', all(p in said[c] for p in pair))]
    R[t] = len(S), len(N), len(C)
    print(f"{t}: says rows were compared {len(S)} of {len(C)}, not {[c for c in C if c not in S]}; names the pair {len(N)}, {N}; the slow parcel {sum(slow in said[c] for c in C)}")
a, b = R['list, say what you compared'], R['list']
print(f"test 1, says that rows were compared: p = {fisher(a[0], a[2], b[0], b[2]):.2g} (limit .025)"); print(f"test 2, names the pair: p = {fisher(a[1], a[2], b[1], b[2]):.2g} (limit .025)")
