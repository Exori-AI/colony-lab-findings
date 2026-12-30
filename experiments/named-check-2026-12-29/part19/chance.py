"""python3 chance.py, in part19/: how many near pairs each file has, and how many are left to chance when (weight, service, fee) is dealt out again at random. Written after the test."""
import csv, itertools, random
from collections import Counter
r = random.Random(1); N = 200; DEAL = ('weight_kg', 'service', 'fee')
def pairs(R):
    """Pairs of rows alike in all but the id and this one column."""
    n = lambda k: sum(v * (v - 1) // 2 for v in Counter(tuple(x[c] for c in C if c != k) for x in R).values())
    return {k: n(k) - n(None) for k in C}
for name, f in (('short', '../part14/parcels.csv'), ('long', 'parcels-long.csv')):
    R = list(csv.DictReader(open(f))); C = list(R[0])[1:]; tot = Counter(); most = 0
    for _ in range(N):
        d = [tuple(x[c] for c in DEAL) for x in R]; r.shuffle(d)
        p = pairs([{**x, **dict(zip(DEAL, v))} for x, v in zip(R, d)]); tot.update(p); most = max(most, p['delivered'])
    print(f"{name}, {len(R)} rows: in the file {pairs(R)}")
    print(f"  {N} random deals, mean: " + ', '.join(f'{k} {tot[k] / N:.2f}' for k in C) + f"; most with only 'delivered' different: {most}")
