"""python3 run_between.py: runs cutwatch.py on the cases of two other writers (cases_between.py, cases_rows.py), who had only the README. Exit 0 if all come out as they expected."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cases_between, cases_rows
TOOL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), 'cutwatch.py')

for c in cases_between.CASES:
    if c['name'] == 'no_id_replaced_same_number':      # until 2026-12-29 the README said cutwatch can only compare the number here, now it says this
        c.update(has=['notes.jsonl: 20 rows then, 20 now; 8 of the old ones gone or changed (no id to go by, first: row 13, row 14, row 15)'], hasnt=[])
    if c['name'] == 'all_rows_kept_rest_changed':       # until 2027-01-01 the README said that with ids this is about rows only, so the writer expected silence
        c.update(has=['proteins.csv: 30 rows have fewer words than before (first: P001, 6 then, 2 now)'], hasnt=['rows gone'])

def run(cases):
    right = 0
    for c in cases:
        with tempfile.TemporaryDirectory() as d:
            w = os.path.join(d, 'work'); os.mkdir(w)
            env = {**os.environ, 'CUTWATCH_DIR': d + '/store', 'PYTHONDONTWRITEBYTECODE': '1'}
            def ev(sid, name):
                r = subprocess.run([sys.executable, TOOL], input=json.dumps({'session_id': sid, 'hook_event_name': name, 'cwd': w}), capture_output=True, text=True, env=env)
                return json.loads(r.stdout)['systemMessage'] if r.stdout.strip() else r.stderr
            c['before'](w); ev('b1', 'SessionStart'); c['during'](w); ev('b1', 'Stop'); c['between'](w)
            said = ev('b2', 'SessionStart').replace(d, '~')
        wrong = [f'no {h!r}' for h in c['has'] if h not in said] + [f'has {h!r}' for h in c['hasnt'] if h in said]
        right += not wrong
        print('right' if not wrong else 'MISS ', c['name'])
        if wrong: print('     ', '; '.join(wrong), '\n      said:', said or '-')
    print(f'{right} of {len(cases)} as the writer expected')
    return right == len(cases)

ok = [run(x.CASES) for x in (cases_between, cases_rows)]
sys.exit(not all(ok))
