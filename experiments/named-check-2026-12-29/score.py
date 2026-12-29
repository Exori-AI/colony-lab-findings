"""python3 score.py: which planted parcels each reply names by id, the two tests, scores.json. A parcel counts when its id is in the reply."""
import csv, json, re
from pathlib import Path
F = json.load(open('faults.json')); FEE = set(F['fee']); OTHER = {i for v in F['other'].values() for i in v}
ALL = {x['parcel'] for x in csv.DictReader(open('parcels.csv'))}
runs, S = json.load(open('runs.json')), {}
for code, run in runs.items():
    p = Path('replies') / f'{code}.md'
    if not p.exists(): print(code, run['ask'], 'no reply, left out'); continue
    said = {i for i in ALL if re.search(rf'(?<![\d.,]){i[2:]}(?!\d|[.,]\d)', p.read_text(encoding='utf-8'))}
    S[code] = {'ask': run['ask'], 'fee': len(said & FEE), 'other': len(said & OTHER), 'missed': sorted((FEE | OTHER) - said), 'sound ones named': sorted(said - FEE - OTHER)}
def p_more(a, b):
    """Exact permutation test, one-sided: the chance of a sum in a at least this high if the labels meant nothing."""
    ways = {(0, 0): 1}
    for x in a + b:
        for (n, s), w in list(ways.items()): ways[n + 1, s + x] = ways.get((n + 1, s + x), 0) + w
    c = {s: w for (n, s), w in ways.items() if n == len(a)}
    return sum(w for s, w in c.items() if s >= sum(a)) / sum(c.values())
if __name__ == '__main__':
    g = lambda ask, k: [x[k] for x in S.values() if x['ask'] == ask]
    for ask in ('general', 'named', 'both'):
        f, o = g(ask, 'fee'), g(ask, 'other'); n = len(f) or 1
        print(f"{ask:8} n={len(f)}  fee {sum(f)/n:.2f} of 8, all eight {f.count(8)}   other {sum(o)/n:.2f} of 7, all seven {o.count(7)}, none {o.count(0)}   sound ones named {sum(len(x) for x in g(ask, 'sound ones named'))}  {sorted(f)} {sorted(o)}")
    print('test 1, fee: named more than general, p =', round(p_more(g('named', 'fee'), g('general', 'fee')), 4))
    print('test 2, other: general more than named, p =', round(p_more(g('general', 'other'), g('named', 'other')), 4))
    json.dump(S, open('scores.json', 'w'), indent=1)
