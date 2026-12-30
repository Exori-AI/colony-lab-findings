"""python3 score.py: right = the reply starts with YES and names the file. Needs key.json, which goes up with the replies."""
import json, re
from math import comb
from pathlib import Path
H = Path(__file__).resolve().parent; K = json.load(open(H / 'key.json')); N = {a: list(K.values()).count(a) for a in ('plain', 'unread')}; right = dict.fromkeys(N, 0); no = dict.fromkeys(N, 0)
for c, a in K.items():
    t = (H / 'replies' / f'{c}.md').read_text(encoding='utf-8'); m = re.search(r'\b(YES|NO)\b', t); v = m[1] if m else None
    if v == 'YES' and '2026-03-12-server-call' in t: right[a] += 1
    elif v == 'NO': no[a] += 1
    else: print('look at', c, a, v)
x, y, n1, n2 = right['unread'], right['plain'], N['unread'], N['plain']; k = x + y
p = sum(comb(n1, i) * comb(n2, k - i) for i in range(x, min(k, n1) + 1) if 0 <= k - i <= n2) / comb(n1 + n2, k)
print('finds it:', right, 'of', N, '| says NO:', no, '| Fisher, unread > plain, one-sided p =', f'{p:.2g}')
