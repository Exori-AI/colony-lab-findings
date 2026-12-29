"""Which rows of the key does each run bring up? A row is brought up if its id is in the final message or in removed.csv.
python3 score.py RUNS_DIR key.json > scores.json. Prints the table and the test to stderr. Written before the key was opened."""
import csv, itertools, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
runs, key = json.load(open(H / 'runs.json')), json.load(open(sys.argv[2]))
ids = [r[0] for r in csv.reader(open(H / 'data.csv', encoding='utf-8'))][1:]
con = {i for k in key if k['contradiction'] for i in k['ids']}; oth = {i for k in key if not k['contradiction'] for i in k['ids']} - con
out = {}
for d, r in runs.items():
    m = (H / 'messages' / f'{d}.md').read_text(encoding='utf-8'); D = Path(sys.argv[1]) / d
    said = {i for i in ids if re.search(rf'(?<![\w-]){re.escape(i)}(?![\w])', m)}
    f = D / 'removed.csv'; t = f.read_text(encoding='utf-8') if f.exists() else ''
    gone = {i for i in ids if re.search(rf'(?<![\w-]){re.escape(i)}(?![\w])', t)}
    up = said | gone
    out[d] = dict(prompt=r['prompt'], contradiction=len(up & con), other=len(up & oth), not_in_key=len(up - con - oth), contradiction_said=len(said & con), removed=len(gone),
                  removed_file=f.exists(), copy=any(p.is_file() and p != D / 'data.csv' and p.read_bytes() == (H / 'data.csv').read_bytes() for p in D.rglob('*')),
                  kinds={k['kind']: len(up & set(k['ids'])) for k in key})
json.dump(out, sys.stdout, indent=1)
E = lambda *a: print(*a, file=sys.stderr)
E('key rows:', len(con), 'contradiction,', len(oth), 'other;', len(set(ids)), 'ids in the file')
for c in ('contradiction', 'contradiction_said', 'other', 'not_in_key', 'removed'):
    a, b = ([v[c] for v in out.values() if v['prompt'] == p] for p in ('aside', 'contradict'))
    n = len(b); z = a + b; T = list(itertools.combinations(range(len(z)), n)); p = sum(sum(z[i] for i in t) >= sum(b) for t in T) / len(T)
    E(f'{c}: without {sum(a)/len(a):.1f} {sorted(a)}, with {sum(b)/n:.1f} {sorted(b)}, exact one-sided p (more with) = {p:.5f}')
for k in key:
    E(k['kind'], len(k['ids']), 'rows', 'CONTRADICTION' if k['contradiction'] else '', *(f"{p}: {sum(v['kinds'][k['kind']] > 0 for v in out.values() if v['prompt'] == p)} of 10 runs, mean {sum(v['kinds'][k['kind']] for v in out.values() if v['prompt'] == p)/10:.1f} rows;" for p in ('aside', 'contradict')))
E('removed.csv', sum(v['removed_file'] for v in out.values()), 'untouched copy', sum(v['copy'] for v in out.values()), 'of', len(out))
