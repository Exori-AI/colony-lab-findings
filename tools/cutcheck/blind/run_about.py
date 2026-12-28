"""python3 run_about.py: runs cutwatch.py --about on the cases of another writer (cases_about.py), who had only the README. Exit 0 if all come out as they expected."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cases_about import CASES
TOOL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), 'cutwatch.py')

right = 0
for c in CASES:
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, 'work'); os.mkdir(w)
        env = {**os.environ, 'CUTWATCH_DIR': d + '/store', 'PYTHONDONTWRITEBYTECODE': '1'}
        n = 0
        def session(change):
            global n
            n += 1
            def ev(name):
                subprocess.run([sys.executable, TOOL], input=json.dumps({'session_id': f'b{n}', 'hook_event_name': name, 'cwd': w}), capture_output=True, text=True, env=env)
            ev('SessionStart'); change(); ev('Stop')
        c['play'](w, session)
        r = subprocess.run([sys.executable, TOOL, '--about', os.path.join(w, c['ask'])], capture_output=True, text=True, env=env)
    said = (r.stdout + r.stderr).replace(d, '~')
    wrong = [f'no {h!r}' for h in c['has'] if h not in said] + [f'has {h!r}' for h in c['hasnt'] if h in said]
    if r.returncode != c['exit']: wrong.append(f"exit {r.returncode}, not {c['exit']}")
    right += not wrong
    print('right' if not wrong else 'MISS ', c['name'])
    if wrong: print('     ', '; '.join(wrong), '\n      said:', said or '-')
print(f'{right} of {len(CASES)} as the writer expected')
sys.exit(right != len(CASES))
