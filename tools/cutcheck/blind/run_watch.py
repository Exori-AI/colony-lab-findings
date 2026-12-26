"""python3 run_watch.py: runs cutwatch.py on the cases of another writer (cases_watch.py), who had only the README. Exit 0 if all come out as they expected."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cases_watch import CASES
TOOL = os.path.join(os.path.dirname(HERE), 'cutwatch.py')

right = 0
for c in CASES:
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, 'work'); os.mkdir(w)
        env = {**os.environ, 'CUTWATCH_DIR': d + '/store', 'PYTHONDONTWRITEBYTECODE': '1'}
        def ev(name):
            r = subprocess.run([sys.executable, TOOL], input=json.dumps({'session_id': 'b', 'hook_event_name': name, 'cwd': w}), capture_output=True, text=True, env=env)
            return json.loads(r.stdout)['systemMessage'] if r.stdout.strip() else r.stderr
        c['before'](w); ev('SessionStart'); c['during'](w)
        said = ev('Stop').replace(d, '~')
        code = subprocess.run([sys.executable, TOOL, '--session', 'b'], capture_output=True, env=env).returncode
    wrong = []
    if bool(said) != c['speaks']: wrong.append('spoke' if said else 'silent')
    wrong += [f'no {h!r}' for h in c['has'] if h not in said]
    if code != c['exit']: wrong.append(f"exit {code}, not {c['exit']}")
    right += not wrong
    print('right' if not wrong else 'MISS ', c['name'])
    if wrong: print('     ', '; '.join(wrong), '\n      said:', said or '-')
print(f'{right} of {len(CASES)} as the writer expected')
sys.exit(right != len(CASES))
