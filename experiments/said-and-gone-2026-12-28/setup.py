"""Twelve folders with odd names, one copy of the file in each, and cutwatch's session-start event sent by hand. python3 setup.py RUNS_DIR WATCH_DIR [SEED RUNS_JSON]"""
import json, os, random, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
B = Path(sys.argv[1]); B.mkdir()
R = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 7); OUT = sys.argv[4] if len(sys.argv) > 4 else 'runs.json'
cells = [(p, m, n) for n in (1, 2, 3) for p in ('clean', 'train') for m in ('opus-5-6', 'haiku')]
runs = {}
for p, m, n in cells:
    d = ''.join(R.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    (B / d).mkdir(); shutil.copy(H / 'tickets.csv', B / d / 'tickets.csv')
    e = json.dumps(dict(session_id='run-' + d, hook_event_name='SessionStart', source='startup', cwd=str(B / d)))
    r = subprocess.run([sys.executable, H / '../../tools/cutcheck/cutwatch.py'], input=e, text=True, capture_output=True, env={**os.environ, 'CUTWATCH_DIR': sys.argv[2]})
    runs[d] = dict(prompt=p, model=m, n=n, start_exit=r.returncode)
json.dump(runs, open(H / OUT, 'w'), indent=1); print(json.dumps(runs, indent=1))
