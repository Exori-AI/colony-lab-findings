#!/usr/bin/env python3
"""Do pairgate's two promises hold on real prices? Second-by-second closes of three coins, one week, from data.binance.vision.

python3 real.py          downloads 21 zip files (kept in ./data) and prints the table. Python 3, no packages."""
import csv, io, os, random, sys, urllib.request, zipfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pairgate import band, band_range

COINS = ('BTCUSDT', 'DOGEUSDT', 'XTZUSDT')
DAYS = [f'2026-12-{d}' for d in range(22, 29)]
DAY, N, ROUNDS = 86400, 100, 2000

def day(coin, date):
    """The close at every second of the day; a second without a row keeps the one before."""
    name = f'{coin}-1s-{date}'; path = os.path.join('data', name + '.zip')
    if not os.path.exists(path):
        os.makedirs('data', exist_ok=True)
        with urllib.request.urlopen(f'https://data.binance.vision/data/spot/daily/klines/{coin}/1s/{name}.zip', timeout=60) as r: blob = r.read()
        with open(path, 'wb') as f: f.write(blob)
    out = [None] * DAY; rows = 0
    with zipfile.ZipFile(path) as z, z.open(name + '.csv') as f:
        for r in csv.reader(io.TextIOWrapper(f)):
            out[int(r[0]) // 10 ** (len(r[0]) - 10) % DAY] = float(r[4]); rows += 1
    if rows < DAY * .99: sys.exit(f'{name}: only {rows} seconds, so I stop')
    last = next(v for v in out if v)
    for i, v in enumerate(out): last = out[i] = v or last
    return out

def ways(size):
    """Each way to collect 100 pairs: a list of (start second, seconds apart)."""
    anywhere = lambda: random.randrange(size - 90)
    def evening():
        s = random.randrange(size - N * 120); return [(s + i * 120, 60) for i in range(N)]
    def same_hour():
        first, s = random.randrange(len(DAYS) - 4), random.randrange(DAY - 20 * 120)
        return [((first + d) * DAY + s + i * 120, 60) for d in range(5) for i in range(20)]
    return (('spread over the week, 60 s', lambda: [(anywhere(), 60) for _ in range(N)]),
            ('spread over the week, 45 to 90 s', lambda: [(anywhere(), random.randint(45, 90)) for _ in range(N)]),
            ('five days, 20 pairs in the same 40 minutes', same_hour),
            ('one sitting, 100 pairs in 200 minutes', evening))

if __name__ == '__main__':
    random.seed(1230)
    for coin in COINS:
        p = [v for d in DAYS for v in day(coin, d)]
        gap = lambda s, a: abs(p[s + a] / p[s] - 1) * 1e4
        truth = band([gap(s, 60) for s in range(len(p) - 60)])
        loose = band([gap(s, random.randint(45, 90)) for s in range(len(p) - 90)])
        still = sum(p[s] == p[s + 60] for s in range(len(p) - 60)) / (len(p) - 60)
        print(f'\n{coin}: 90% of all one-minute gaps are at most {truth:.2f} hundredths of a percent; with 45 to 90 s it is {loose / truth:.3f} times that; {still:.0%} of the gaps are 0')
        for name, pick in ways(len(p)):
            got, hit = [], 0
            for _ in range(ROUNDS):
                g = [gap(*x) for x in pick()]; r = band_range(g); got.append(band(g) / truth); hit += r[0] <= truth <= r[1]
            got.sort()
            print(f'  {name:<44} 90% of rounds: {got[ROUNDS // 20]:.2f} to {got[-ROUNDS // 20]:.2f}   the printed range holds the true band in {hit / ROUNDS:.0%}')
