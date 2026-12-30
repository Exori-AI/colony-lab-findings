#!/usr/bin/env python3
"""How many separate sittings do 100 pairs need? Same prices as real.py, which downloads them.

python3 sittings.py          takes a few minutes. A: the range pairgate prints. B: the same, drawing whole sittings again."""
import random
from real import COINS, DAYS, N, band, band_range, day

ROUNDS, DRAWS = 2000, 300

def redraw(sittings):
    """The middle 90% of the bands you get when you draw whole sittings with replacement."""
    got = sorted(band([g for s in random.choices(sittings, k=len(sittings)) for g in s]) for _ in range(DRAWS))
    return got[DRAWS // 20], got[-DRAWS // 20 - 1]

if __name__ == '__main__':
    random.seed(1231)
    for coin in COINS:
        p = [v for d in DAYS for v in day(coin, d)]
        gap = lambda s: abs(p[s + 60] / p[s] - 1) * 1e4
        truth = band([gap(s) for s in range(len(p) - 60)])
        print(f'\n{coin}', flush=True)
        for k in (1, 2, 5, 10, 20, 50, 100):
            each, a, b = N // k, 0, 0
            for _ in range(ROUNDS):
                sittings = [[gap(s + i * 120) for i in range(each)] for s in (random.randrange(len(p) - each * 120) for _ in range(k))]
                lo, hi = band_range([g for s in sittings for g in s]); a += lo <= truth <= hi
                if k > 1: lo, hi = redraw(sittings); b += lo <= truth <= hi
            print(f'  {k:>3} sittings of {each:>3}   A {a / ROUNDS:.1%}   ' + (f'B {b / ROUNDS:.1%}' if k > 1 else 'B -'), flush=True)
