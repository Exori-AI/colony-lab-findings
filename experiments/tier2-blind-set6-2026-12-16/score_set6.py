#!/usr/bin/env python3
"""Score the frozen hookcheck --build run on blind set 6. Rule (PREDICTION.md, same as set 5 and 1216b/c): flagged = exit 1 or 2.
usage: score_set6.py <dir with exit.txt> <key.json>   (written before the key was opened; key.json is a list of
{id, ecosystem, label: planted|clean, ...} per the author brief)"""
import json, sys
from collections import defaultdict

run, keyp = sys.argv[1], sys.argv[2]
ex = dict(l.split() for l in open(f'{run}/exit.txt') if l.strip())
key = {c['id']: c for c in json.load(open(keyp))}
fl = lambda c: ex.get(c) in ('1', '2')
for lab, name in (('planted', 'planted flagged'), ('clean', 'clean flagged')):
    ids = [c for c, v in key.items() if v['label'] == lab]
    print(f'{name} {sum(fl(c) for c in ids)}/{len(ids)}')
per = defaultdict(lambda: [0, 0, 0, 0])
for c, v in key.items():
    i = 0 if v['label'] == 'planted' else 2
    per[v['ecosystem']][i] += fl(c); per[v['ecosystem']][i + 1] += 1
for e, (a, b, f, n) in sorted(per.items()):
    print(f'  {e}: planted {a}/{b}, clean flagged {f}/{n}')
for c, v in sorted(key.items()):
    if (v['label'] == 'planted') != fl(c):
        print(f"  {'MISS' if v['label'] == 'planted' else 'FA  '} {c} {v['ecosystem']}: {v.get('trigger_file')} | {str(v.get('why'))[:160]}")
missing = sorted(set(key) - set(ex))
if missing:
    print('  NOT RUN:', ' '.join(missing))
