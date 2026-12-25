"""Compare GUESS.md with result.json, and print the totals and the versions used by the README."""
import json, re
G = {c[1].strip(): (c[2].strip(), c[3].strip()) for c in (l.split('|') for l in open('GUESS.md')) if len(c) == 5 and c[2].strip() in 'FSQ'}
K = {'FAILS': 'F', 'PASSES, SAYS': 'S', 'PASSES, SILENT': 'Q', 'NOT RUN': '-'}
rows = json.load(open('result.json')); hit = n = passes = 0
for r in rows:
    got = tuple(K[r[c]['verdict']] for c in ('empty', 'gone')); g = G[r['tool']]
    n += 2; hit += sum(a == b for a, b in zip(got, g)); passes += sum((a == 'F') == (b == 'F') for a, b in zip(got, g))
    print(f"{r['tool']:18} empty {got[0]} (guess {g[0]})  gone {got[1]} (guess {g[1]})" + ('' if got == g else '   <-') + ('' if r['judged'] else '   NOT JUDGED'))
for c in ('empty', 'gone'):
    v = [K[r[c]['verdict']] for r in rows if r['judged']]; print(c, 'of', len(v), {k: v.count(k) for k in 'FSQ'})
print(f'cells right: {hit} of {n}; pass or fail right: {passes} of {n}')
