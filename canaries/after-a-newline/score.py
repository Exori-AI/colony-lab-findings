"""python3 score.py   Prints the three tables from the results files and counts how many of the pushed guesses were right."""
import collections, json, os
from PREDICTION import KINDS, NL
H = os.path.dirname(os.path.abspath(__file__)); ALL = 'yyyy'
def table(name):
    c = collections.defaultdict(list)
    for r in json.load(open(f'{H}/{name}')):
        assert r['n'] is not None, r
        c[r['tool'], r['frame'], r['kind']].append(r['n'] > 0)
    assert all(len(v) == 3 for v in c.values())
    split = [k for k, v in c.items() if len(set(v)) > 1]
    frames = list(dict.fromkeys(f for _, f, _ in c))
    return frames, {(t, f): ''.join('y' if sum(c[t, f, k]) >= 2 else 'n' for k in KINDS) for t in NL for f in frames}, split
F1, T1, _ = table('results.json')
# "every kind it has a rule for" = what it found in the control frame
line = {t: T1[t, 'line'] for t in NL}
guess = {
    'results.json': {'nl': NL, 'tab': NL, 'u003d': {**NL, 'trufflehog': ALL}, 'pct3D': NL},
    'results-undo.json': {'nl': line, 'tab': line, 'u003d': line, 'pct3D': {t: T1[t, 'pct3D'] for t in NL}},
    'results-colour.json': {'grepK': {**NL}, 'logm': {**NL}, 'sed': line},
}
for name, g in guess.items():
    if not os.path.exists(f'{H}/{name}'): print(name, 'not there'); continue
    fr, T, split = table(name); tot = 0
    print(f'\n{name}   letters: {", ".join(KINDS)}   cells split between their three keys: {len(split)}')
    print(' ' * 12, *(f.ljust(6) for f in fr))
    for t in NL: print(t.ljust(12), *(T[t, f].ljust(6) for f in fr))
    for f in g:
        bad = [f'{t}/{k}' for t in NL for a, b, k in zip(g[f][t], T[t, f], KINDS) if a != b]
        tot += 24 - len(bad); print(f'  {f}: {24 - len(bad)} of 24 right', ('wrong: ' + ', '.join(bad)) if bad else '')
    print(f'  together {tot} of {24 * len(g)}')
