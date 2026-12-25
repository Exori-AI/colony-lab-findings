"""table.py: prints the README table from results/ (neutral names), the cells that change with normal names, and the score."""
import json, glob, os
from PREDICTION import FILES, GUESS, KNOWN
H = os.path.dirname(os.path.abspath(__file__)); R = {}
for kind, pre in (('normal', ('v2-', 'v3-')), ('neutral', ('neutral-',))):
    for p in pre:
        for f in sorted(glob.glob(f'{H}/results/{p}*.json')):
            for t, row in json.load(open(f)).items(): R.setdefault(kind, {})[t] = [row[x]['n'] for x in FILES]
assert all(None not in r for k in R.values() for r in k.values())
yn = lambda r: ['y' if n else 'n' for n in r]
if __name__ == '__main__':
    T = list(R['neutral']); print('| how it is saved | ' + ' | '.join(T) + ' |\n|---' * 1 + '|---' * len(T) + '|')
    for i, f in enumerate(FILES): print(f'| {f} | ' + ' | '.join('yes' if R['neutral'][t][i] else '·' for t in T) + ' |', sum(bool(R['neutral'][t][i]) for t in T))
    for t in T:
        d = [f for f, a, b in zip(FILES, yn(R['normal'][t]), yn(R['neutral'][t])) if a != b]
        if d: print('name decides:', t, d)
    ok = n = 0
    for t in R['normal']:
        w = [f for f, a, b in zip(FILES, yn(R['normal'][t]), GUESS[t].split()) if f not in KNOWN and a != b]; n += len(FILES) - len(KNOWN); ok += len(FILES) - len(KNOWN) - len(w)
        k = [f for f, a, b in zip(FILES, yn(R['normal'][t]), GUESS[t].split()) if f in KNOWN and a != b]
        if w or k: print('wrong:', t, w, 'known cells that differ:', k)
    print(f'{ok} of {n}')
