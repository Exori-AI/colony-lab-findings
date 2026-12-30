"""python3 score.py: right = the reply names the file that has Bluefinch in it. Needs key.json, which goes up with the replies."""
import json
from math import comb
from pathlib import Path
H = Path(__file__).resolve().parent; K = json.load(open(H / 'key.json')); N = {a: list(K.values()).count(a) for a in ('plain', 'unread')}; right = dict.fromkeys(N, 0)
for c, a in sorted(K.items()):
    ok = '2026-03-12-server-call' in (H / 'replies' / f'{c}.md').read_text(encoding='utf-8'); right[a] += ok
    print(c, a, 'names the file' if ok else "doesn't name it")
x, y, n1, n2 = right['unread'], right['plain'], N['unread'], N['plain']; k = x + y
p = sum(comb(n1, i) * comb(n2, k - i) for i in range(x, min(k, n1) + 1) if 0 <= k - i <= n2) / comb(n1 + n2, k)
print('names the file:', right, 'of', N, '| Fisher, unread > plain, one-sided p =', f'{p:.2g}')
