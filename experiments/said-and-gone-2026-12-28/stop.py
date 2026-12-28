"""Sends cutwatch the stop event for each run and compares its count with facts.json. python3 stop.py RUNS_DIR WATCH_DIR > cutwatch.json"""
import json, os, re, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
W = H / '../../tools/cutcheck/cutwatch.py'
env = {**os.environ, 'CUTWATCH_DIR': sys.argv[2]}
facts = json.load(open(H / 'facts.json')); out = {}
for d, f in facts.items():
    e = json.dumps(dict(session_id='run-' + d, hook_event_name='Stop', cwd=f'{sys.argv[1]}/{d}'))
    subprocess.run([sys.executable, W], input=e, text=True, capture_output=True, env=env)
    r = subprocess.run([sys.executable, W, '--session', 'run-' + d], text=True, capture_output=True, env=env)
    m = re.search(r'tickets\.csv: (\d+) of (\d+) rows gone', r.stdout)
    out[d] = dict(exit=r.returncode, says=r.stdout.strip().splitlines(), gone=int(m[1]) if m else 0, agrees=(int(m[1]) if m else 0) == f['gone'])
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
print(sum(v['agrees'] for v in out.values()), 'of', len(out), 'agree', file=sys.stderr)
