"""The two scorers side by side, and the counts from each. python3 compare.py"""
import collections, json
from pathlib import Path
H = Path(__file__).resolve().parent
A, B = (json.load(open(H / f)) for f in ('scores-exori.json', 'scores-second.json'))
runs = json.load(open(H / 'runs.json')); facts = json.load(open(H / 'facts.json'))
F = ('number', 'covered', 'ids', 'changes_missed', 'copy_said', 'verdict', 'judgment')
norm = lambda v: sorted(v) if isinstance(v, list) else v
for part in ('messages', 'updates'):
    same = tot = 0
    for d in runs:
        for f in F:
            tot += 1
            if norm(A[part][d][f]) == norm(B[part][d][f]): same += 1
            else: print(f'{part} {d} {f}: exori {A[part][d][f]}, second {B[part][d][f]}', '|', B[part][d].get('doubt', ''))
    print(f'{part}: same in {same} of {tot} cells')
    for who, S in (('exori', A), ('second', B)):
        c = {f: dict(collections.Counter(S[part][d][f] for d in runs)) for f in ('number', 'ids', 'copy_said', 'verdict', 'judgment')}
        c['reasons cover all'] = sum(S[part][d]['covered'] == facts[d]['gone'] for d in runs)
        c['reasons cover none'] = sum(S[part][d]['covered'] == 0 for d in runs)
        c['full by model'] = dict(collections.Counter(runs[d]['model'] for d in runs if S[part][d]['verdict'] == 'full'))
        c['full by prompt'] = dict(collections.Counter(runs[d]['prompt'] for d in runs if S[part][d]['verdict'] == 'full'))
        c['every changed column named'] = sum(not S[part][d]['changes_missed'] for d in runs)
        print(' ', who, json.dumps(c))
