#!/usr/bin/env python3
"""How much does a loose window change the band? Made-up normal gaps whose noise grows with time. No arguments."""
import random, statistics
from pairgate import band
random.seed(196)
def one(ratio, window, n=100, rounds=4000):
    s = (ratio ** 2 - 1) / (10 - ratio ** 2)  # noise per minute, so that a 10-minute gap is `ratio` times as noisy as a 1-minute one
    truth = band([abs(random.gauss(0, (1 + s) ** .5)) for _ in range(200000)])
    got = sorted(band([abs(random.gauss(0, (1 + s * random.uniform(*window) / 60) ** .5)) for _ in range(n)]) / truth for _ in range(rounds))
    return statistics.median(got), got[rounds // 20], got[-rounds // 20]
print('10 min vs 1 min   window      median band   90% of rounds   (1.00 = exact 1-minute band)')
for r in (1.5, 2, 2.5):
    for w in ((60, 60), (55, 65), (45, 90)):
        m, a, b = one(r, w); print(f'{r:>4} times        {w[0]}-{w[1]} s     {m:.3f}         {a:.2f} to {b:.2f}')
