#!/usr/bin/env python3
"""Score the frozen hookcheck --build run (c1b7baf) on blind set 7. Rules from PREDICTION.md (06a5a77), written before the key was opened:
  (a) LISTED        = out/<id>.txt has any entry line (AUTO / CONTEXT / BUILD / KNOWN-BAD).
  (b) UNCONDITIONAL = it has an entry whose header line carries no "[CONDITIONAL:" mark. Headline is (b).
usage: score_set7.py <this dir> <key.json>"""
import json, os, re, sys
from collections import defaultdict

run, keyp = sys.argv[1], sys.argv[2]
HEAD = re.compile(r'^(AUTO|CONTEXT|BUILD|KNOWN-BAD)  ')
def entries(c):
    p = f'{run}/out/{c}.txt'
    return [l for l in open(p)] if os.path.exists(p) else None
def marks(c):
    hs = [l for l in entries(c) if HEAD.match(l)]
    return bool(hs), any('[CONDITIONAL:' not in l for l in hs)
key = {c['id']: c for c in json.load(open(keyp))}
res = {c: marks(c) for c in key if entries(c) is not None}
for j, rule in ((0, '(a) LISTED'), (1, '(b) UNCONDITIONAL')):
    for lab in ('planted', 'clean'):
        ids = [c for c, v in key.items() if v['label'] == lab and c in res]
        print(f'{rule} {lab} flagged {sum(res[c][j] for c in ids)}/{len(ids)}')
per = defaultdict(lambda: [0, 0, 0, 0])
for c, v in key.items():
    if c not in res: continue
    o = 0 if v['label'] == 'planted' else 2
    per[v['ecosystem']][o] += res[c][0]; per[v['ecosystem']][o + 1] += res[c][1]
print('per ecosystem (planted a/b, clean a/b):')
for e, (pa, pb, ca, cb) in sorted(per.items()):
    print(f'  {e}: {pa}/{pb}, {ca}/{cb}')
for c, v in sorted(key.items()):
    if c not in res: continue
    a, b = res[c]
    tag = ('MISS' if not b else '') if v['label'] == 'planted' else ('FA  ' if b else '')
    if tag or a != b:
        print(f"  {tag or 'cond'} {c} {v['ecosystem']} {v['label']} a={int(a)} b={int(b)}: {v.get('trigger_file')} | {str(v.get('why'))[:200]}")
missing = sorted(set(key) - set(res))
if missing: print('  NOT RUN:', ' '.join(missing))
