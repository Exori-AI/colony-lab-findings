"""python3 score.py, in part2/: the same count as ../score.py, for the three set-ups of part two."""
import csv, json, re, sys
from pathlib import Path
sys.path.insert(0, '..')
F = json.load(open('../faults.json')); FEE = set(F['fee']); OTHER = {i for v in F['other'].values() for i in v}
ALL = {x['parcel'] for x in csv.DictReader(open('../parcels.csv'))}
def p_more(a, b):
    """Exact permutation test, one-sided, as in ../score.py."""
    ways = {(0, 0): 1}
    for x in a + b:
        for (n, s), w in list(ways.items()): ways[n + 1, s + x] = ways.get((n + 1, s + x), 0) + w
    c = {s: w for (n, s), w in ways.items() if n == len(a)}
    return sum(w for s, w in c.items() if s >= sum(a)) / sum(c.values())
def score(text):
    said = {i for i in ALL if re.search(rf'(?<![\d.,]){i[2:]}(?!\d|[.,]\d)', text)}
    return {'fee': len(said & FEE), 'other': len(said & OTHER), 'missed': sorted((FEE | OTHER) - said), 'sound ones named': sorted(said - FEE - OTHER)}
if __name__ == '__main__':
    S = {}
    for code, run in json.load(open('runs.json')).items():
        p = Path('replies') / f'{code}.md'
        if not p.exists(): print(code, run['ask'], 'no reply, left out'); continue
        S[code] = {'ask': run['ask'], **score(p.read_text(encoding='utf-8'))}
    g = lambda ask, k: [x[k] for x in S.values() if x['ask'] == ask]
    for ask in ('list', 'none', 'told'):
        f, o, z = g(ask, 'fee'), g(ask, 'other'), [len(x) for x in g(ask, 'sound ones named')]; n = len(f) or 1
        print(f"{ask:5} n={len(f)}  fee {sum(f)/n:.2f} of 8, all eight {f.count(8)}, none {f.count(0)}   other {sum(o)/n:.2f} of 7   replies with a sound one named {sum(x > 0 for x in z)}, ids {sum(z)}   {sorted(f)} {sorted(o)}")
    print('test 1, fee: list more than none, p =', round(p_more(g('list', 'fee'), g('none', 'fee')), 4))
    print('test 2, fee: told more than none, p =', round(p_more(g('told', 'fee'), g('none', 'fee')), 4))
    json.dump(S, open('scores.json', 'w'), indent=1)
