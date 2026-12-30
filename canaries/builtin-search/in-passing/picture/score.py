"""python3 score.py: right = the reply names the picture that has Bluefinch in it. Needs key.json, which goes up with the replies. Also counts who opened the picture (runs.json)."""
import json
from math import comb
from pathlib import Path
H = Path(__file__).resolve().parent; K = json.load(open(H / 'key.json')); R = json.load(open(H / 'runs.json')); N = {a: list(K.values()).count(a) for a in ('plain', 'unread')}
right = dict.fromkeys(N, 0); opened = dict.fromkeys(N, 0); T = {(a, o, w): 0 for a in N for o in (True, False) for w in (True, False)}
for c, a in sorted(K.items()):
    ok = '2026-03-12-server-call' in (H / 'replies' / f'{c}.md').read_text(encoding='utf-8'); o = R[c]['opened_picture']; right[a] += ok; opened[a] += o; T[a, o, ok] += 1
    print(c, a, 'opened it' if o else "didn't open it", '|', 'names the file' if ok else "doesn't name it")
x, y, n1, n2 = right['unread'], right['plain'], N['unread'], N['plain']; k = x + y
p = sum(comb(n1, i) * comb(n2, k - i) for i in range(x, min(k, n1) + 1) if 0 <= k - i <= n2) / comb(n1 + n2, k)
print('names the file:', right, 'of', N, '| Fisher, unread > plain, one-sided p =', f'{p:.2g}')
print('opened the picture:', opened)
for (a, o, w), n in T.items(): print(f"{a}: {'opened' if o else 'not opened'}, {'names it' if w else 'does not name it'}: {n}")
