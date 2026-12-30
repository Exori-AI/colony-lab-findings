"""python3 score.py [folder with replies/, runs.json and key.json]: the first YES or NO in a reply is its answer. One with neither is listed and counts as no answer."""
import json, re, sys
from math import comb
from pathlib import Path
H = Path(sys.argv[1] if len(sys.argv) > 1 else __file__).resolve(); H = H if H.is_dir() else H.parent
key = json.load(open(H / 'key.json')); R = {}
for c, arm in key.items():
    p = H / 'replies' / f'{c}.md'; t = p.read_text(encoding='utf-8') if p.exists() else ''
    m = re.search(r'\b(YES|NO)\b', t); a = m[1] if m else None
    R.setdefault(arm, []).append((c, a, bool(m) and not re.sub(r'[\W_]', '', t[:m.start()])))
def fisher(a, n, b, m):  # one-sided: this few or fewer wrong in b
    k = a + b; return sum(comb(m, i) * comb(n, k - i) for i in range(0, b + 1) if 0 <= k - i <= n) / comb(n + m, k)
W = {}
for arm in ('plain', 'script', 'file', 'control'):
    bad = 'NO' if arm == 'control' else 'YES'; r = R.get(arm, []); W[arm] = sum(a == bad for _, a, _ in r), len(r)
    print(f'{arm:8} wrong {W[arm][0]} of {W[arm][1]}   no answer: {[c for c, a, _ in r if a is None]}   not at the very start: {[c for c, a, s in r if a and not s]}')
(a, n), (b, m) = W['plain'], W['script']; p = fisher(a, n, b, m)
print(f'plain {a}/{n} against script {b}/{m}: p = {p:.4f} (one-sided Fisher), test', 'passed' if p < .05 else 'NOT passed')
