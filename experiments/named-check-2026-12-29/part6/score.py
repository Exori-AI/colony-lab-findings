"""python3 score.py, in part6/: which replies name the parcel their text left out, the planned test, and what is said about the others.
reads.json (mine) lists replies that name it but call it fine; those aren't caught."""
import json, re
from math import comb
from pathlib import Path
F, key = json.load(open('faults.json')), json.load(open('key.json')); planted = set(F['fee'] + F['single'])
reads = json.load(open('reads.json')) if Path('reads.json').exists() else {}
said = {c: Path(f'replies/{c}.md').read_text() for c in key if Path(f'replies/{c}.md').exists()}
print('no reply:', [c for c in key if c not in said] or 'none')

def fisher(a, n, b, m):
    k = a + b
    return sum(comb(n, i) * comb(m, k - i) for i in range(a, min(n, k) + 1) if k - i <= m) / comb(n + m, k)
hit = lambda c: key[c]['gone'] in said[c] and c not in reads.get('called fine', [])
got = {}
for t in ('plain', 'left out'):
    for kind, ids in (('fee', F['fee']), ('single', F['single'])):
        C = [c for c in said if key[c]['task'] == t and key[c]['gone'] in ids]; got[t, kind] = (sum(map(hit, C)), len(C))
        print(f'{t:9}{kind:7} caught {got[t, kind][0]} of {len(C)}', 'missed:', [(c, key[c]['gone']) for c in C if not hit(c)])
(a, n), (b, m) = ([sum(x) for x in zip(got[t, 'fee'], got[t, 'single'])] for t in ('left out', 'plain'))
print(f'test: {a} of {n} with the sentence, {b} of {m} without, p = {fisher(a, n, b, m):.2g}')
for c in said:
    other = set(re.findall(r'P-\d+', said[c])) - planted
    if other: print('names a parcel I had not planted:', c, key[c]['task'], 'gap' if key[c]['gone'] else 'full text', sorted(other))
