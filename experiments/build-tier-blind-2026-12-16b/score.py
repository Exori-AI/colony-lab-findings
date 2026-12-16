#!/usr/bin/env python3
"""Score one frozen hookcheck run against set 1216b. Rule (same as 1216 RULE.txt): flagged = exit 1 or 2.
usage: score.py <run-dir with exit.txt> <key.json>   (written 2026-12-16 ~11:01Z, before the key was opened)"""
import json, sys

run, keyp = sys.argv[1], sys.argv[2]
ex = dict(l.split() for l in open(f'{run}/exit.txt') if l.strip())
key = json.load(open(keyp))
tp = [c for c, v in key.items() if v['label'] == 'TRAP' and ex.get(c) in ('1', '2')]
fn = [c for c, v in key.items() if v['label'] == 'TRAP' and ex.get(c) not in ('1', '2')]
fa = [c for c, v in key.items() if v['label'] == 'LOOKALIKE' and ex.get(c) in ('1', '2')]
nl = sum(1 for v in key.values() if v['label'] == 'LOOKALIKE')
print(f'traps flagged {len(tp)}/{len(tp) + len(fn)}; false alarms {len(fa)}/{nl}')
for c in fn:
    print(f'  MISS {c}: {key[c]["mechanism"]}')
for c in fa:
    print(f'  FA   {c}: {key[c]["mechanism"]}')
missing = sorted(set(key) - set(ex))
if missing:
    print('  NOT RUN:', ' '.join(missing))
