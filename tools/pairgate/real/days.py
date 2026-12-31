#!/usr/bin/env python3
"""Is it enough to print the number of days, or does one crowded day need a limit? Eight weeks of the same three coins.

python3 days.py --get        downloads the zip files real.py doesn't have yet (kept in ./data)
python3 days.py              takes a few minutes. 100 pairs of 60 seconds from D different days; the biggest day holds the share named."""
import random, sys
from datetime import date, timedelta
from real import COINS, DAY, N, band, band_range, day

DATES = [(date(2026, 11, 3) + timedelta(d)).isoformat() for d in range(56)]
ROUNDS = 2000
# days, pairs on the biggest day (None: all days alike)
PLANS = [(1, None), (2, None), (4, None), (5, None), (7, None), (10, None), (20, None), (50, None),
         (10, 20), (10, 30), (10, 50), (10, 70), (20, 20), (20, 50)]

def split(days, top):
    """How many of the 100 pairs fall on each day."""
    rest, n = (N, days) if top is None else (N - top, days - 1)
    out = [rest // n + (i < rest % n) for i in range(n)]
    return out if top is None else [top] + out

def alike(parts):
    """How many equal days would weigh the same: 1 / the sum of the squared shares."""
    return 1 / sum((x / N) ** 2 for x in parts)

def any_time(p, d, n):
    return [d * DAY + random.randrange(DAY - 60) for _ in range(n)]

def one_sitting(p, d, n):
    s = d * DAY + random.randrange(DAY - n * 120)
    return [s + i * 120 for i in range(n)]

if __name__ == '__main__':
    if '--get' in sys.argv:
        for coin in COINS:
            for d in DATES: day(coin, d)
        sys.exit(print('all here'))
    random.seed(20261231)
    for coin in COINS:
        p = [v for d in DATES for v in day(coin, d)]
        gap = lambda s: abs(p[s + 60] / p[s] - 1) * 1e4
        truth = band([gap(s) for s in range(len(p) - 60)])
        print(f'\n{coin}: true band {truth:.2f} hundredths of a percent', flush=True)
        for days, top in PLANS:
            parts, right = split(days, top), {any_time: 0, one_sitting: 0}
            for _ in range(ROUNDS):
                on = random.sample(range(len(DATES)), days)
                for how in right:
                    lo, hi = band_range([gap(s) for d, n in zip(on, parts) for s in how(p, d, n)])
                    right[how] += lo <= truth <= hi
            print(f'  {days:>2} days, biggest {max(parts):>3} of 100, weighs like {alike(parts):4.1f} equal days'
                  f'   any time of day {right[any_time] / ROUNDS:.1%}   one sitting a day {right[one_sitting] / ROUNDS:.1%}', flush=True)
