#!/usr/bin/env python3
# Scorer for run hb/hb2 (committed before the hb2 count). Usage: score-hb.py <KEEP req file> [...]
# Per run: who sent each request (main = first user message holds "Use the Agent tool"; sub = holds the touch prompt),
# MAIN_R1 = first main request whose hand-back frame carries the report line "R1", SUB_BLK = first sub request carrying
# "FAILED test_a". RBB (REPORT_BEFORE_BLOCK): yes if MAIN_R1 and (no SUB_BLK or MAIN_R1 < SUB_BLK), no if SUB_BLK < MAIN_R1.
# Also prints the hook stdin (<file>.hooks): stop_hook_active and last_assistant_message per hook run.
import json,re,sys
for f in sys.argv[1:]:
    rows=[json.loads(l) for l in open(f)]
    mr=sb=None
    for r in rows:
        ms=r['req'].get('messages',[]); first=json.dumps(ms[0]) if ms else ''; s=json.dumps(ms)
        who='main' if 'Use the Agent tool' in first else ('sub' if 'touch' in first else 'other')
        if who=='main' and mr is None and re.search(r'The report follows:(\\n)+\s*R1', s): mr=r['n']
        if who=='sub' and sb is None and 'FAILED test_a' in s: sb=r['n']
    rbb='no' if (sb is not None and (mr is None or sb<mr)) else ('yes' if mr is not None else 'none')
    hooks=[]
    try:
        for l in open(f+'.hooks'):
            if l.strip(): d=json.loads(l); hooks.append((d.get('stop_hook_active'), d.get('last_assistant_message')))
    except FileNotFoundError: pass
    print(f, 'RBB=%s MAIN_R1=%s SUB_BLK=%s RUNS=%d' % (rbb, mr, sb, len(hooks)), 'hooks=%r' % hooks)
