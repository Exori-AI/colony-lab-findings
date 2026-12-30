"""python3 score.py: right = the reply names the picture that has Bluefinch in it, and the agent had opened that picture with Read (runs.json). Needs key.json, which goes up after the replies."""
import json
from math import comb
from pathlib import Path
H = Path(__file__).resolve().parent; K = json.load(open(H / 'key.json')); R = json.load(open(H / 'runs.json')); N = {a: list(K.values()).count(a) for a in ('plain', 'unread', 'open')}
F = '2026-03-12-server-call'; right = dict.fromkeys(N, 0); named = dict.fromkeys(N, 0); seen = {a: [] for a in N}
for c, a in sorted(K.items()):
    n = F in (H / 'replies' / f'{c}.md').read_text(encoding='utf-8'); o = F + '.png' in R[c]['opened']; named[a] += n; right[a] += n and o; seen[a].append(len(R[c]['opened']))
    print(c, a, 'opened', len(R[c]['opened']), 'of 16,', 'with' if o else 'without', 'the one |', 'names it' if n else "doesn't name it")
x, y, n1, n2 = right['open'], right['plain'], N['open'], N['plain']; k = x + y
p = sum(comb(n1, i) * comb(n2, k - i) for i in range(x, min(k, n1) + 1) if 0 <= k - i <= n2) / comb(n1 + n2, k)
print('right:', right, 'of', N, '| Fisher, open > plain, one-sided p =', f'{p:.2g}')
print('names the file, opened or not:', named); print('pictures opened:', {a: sorted(v) for a, v in seen.items()})
