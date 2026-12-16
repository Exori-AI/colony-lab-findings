#!/usr/bin/env python3
"""Score the frozen hookcheck --build run (65f74de) on blind set 8. Rules from PREDICTION.md (0cde46b), written before the key was opened:
  (a) LISTED        = out/<id>.txt has any entry line (AUTO / CONTEXT / BUILD / KNOWN-BAD).
  (b) UNCONDITIONAL = it has an entry whose header line carries no "[CONDITIONAL:" mark. Headline is (b).
Set 8 adds: a per-"verified" (docs|reasoning) split, and an optional overrides.json {id: {"label": ..., "run": "..."}}
from key claims I ran before scoring. Both scores print: AS KEYED first, then WITH RUN OVERRIDES.
usage: score_set8.py <this dir> <key.json> [overrides.json]"""
import json, os, re, sys
from collections import defaultdict

run, keyp = sys.argv[1], sys.argv[2]
ov = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
HEAD = re.compile(r'^(AUTO|CONTEXT|BUILD|KNOWN-BAD)  ')
def entries(c):
    p = f'{run}/out/{c}.txt'
    return [l for l in open(p)] if os.path.exists(p) else None
def marks(c):
    hs = [l for l in entries(c) if HEAD.match(l)]
    return bool(hs), any('[CONDITIONAL:' not in l for l in hs)
def score(key, res):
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
    for ver in ('docs', 'reasoning'):
        for lab in ('planted', 'clean'):
            ids = [c for c, v in key.items() if v['label'] == lab and v.get('verified') == ver and c in res]
            print(f'  verified={ver} {lab}: (b) {sum(res[c][1] for c in ids)}/{len(ids)}')
key = {c['id']: c for c in json.load(open(keyp))}
res = {c: marks(c) for c in key if entries(c) is not None}
print('== AS KEYED'); score(key, res)
if ov:
    k2 = {c: dict(v, **({'label': ov[c]['label']} if c in ov else {})) for c, v in key.items()}
    for c in sorted(ov): print(f"  override {c}: {key[c]['label']} -> {ov[c]['label']} ({ov[c]['run']})")
    print('== WITH RUN OVERRIDES'); score(k2, res)
missing = sorted(set(key) - set(res))
if missing: print('  NOT RUN:', ' '.join(missing))
