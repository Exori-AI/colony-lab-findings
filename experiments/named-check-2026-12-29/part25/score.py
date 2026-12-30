"""python3 score.py [labels.json]: the test and the counts of PLAN.md. Needs key.json and the labels."""
import json, sys
from math import comb
key = json.load(open('key.json')); L = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'labels.json')); runs = json.load(open('runs.json'))
def fisher(a, n, b, m):
    N, K = n + m, a + b; p = lambda x: comb(n, x) * comb(m, K - x) / comb(N, K); q = p(a)
    return sum(p(x) for x in range(max(0, K - m), min(n, K) + 1) if p(x) <= q * (1 + 1e-9))
assert set(L) >= set(runs) and all(v['twice'] in ('yes', 'noplace', 'wrong', 'no') and v['normal'] in ('yes', 'no') and (v['extra'] is None or type(v['extra']) is int) for v in L.values()), 'a label is missing or not one of the allowed ones'
used = {c for c in key if c in runs and runs[c]['answered_by'] == ['claude-sonnet-5-6']}
print('left out:', {c: key[c] for c in key if c not in used} or 'none'); T = {}
for arm in ('number', 'any'):
    C = sorted(c for c in used if key[c] == arm); v = [L[c]['twice'] for c in C]; T[arm] = (v.count('yes'), len(C))
    print(arm, len(C), 'replies; twice:', {k: v.count(k) for k in ('yes', 'noplace', 'wrong', 'no')},
          '; surplus rows given:', sorted((L[c]['extra'] for c in C if L[c]['extra'] is not None)), '; sent to normal rows:', sum(L[c]['normal'] == 'yes' for c in C))
print("Fisher's exact, two-sided, yes against the rest: p = %.4f" % fisher(*T['number'], *T['any']))
