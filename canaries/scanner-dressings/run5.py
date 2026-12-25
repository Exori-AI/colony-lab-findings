"""run5.py SCANDIR: checks PREDICTION5.py. run3.py's test, with the line that turns decimal lists into text (the real perl line, not a copy in Python). Writes results/decimal-cost.json."""
import concurrent.futures as cf, json, os, subprocess, sys
import run3
from dress import token
LINE = r's/\b\d{1,3}(?:[,\s]+\d{1,3}){19,}\b/join "",map chr,$&=~m{\d+}g/ge'
def join(b): return subprocess.run(['perl', '-0pe', LINE], input=b, capture_output=True, check=True).stdout
run3.join = join
c = f'greeting {list(token().encode())}\n'.encode()
for t in run3.BIN: assert not run3.scan(t, c) and run3.scan(t, join(c)), f'{t}: control failed'
files = sorted({os.path.realpath(os.path.join(d, f)) for r in run3.ROOTS for d, _, fs in os.walk(r) for f in fs if f.endswith(('.py', '.js', '.mjs', '.ts'))})
files = [f for f in files if os.path.isfile(f)]
with cf.ThreadPoolExecutor(6) as ex: rows = [r for r in ex.map(run3.one, files) if r['changed']]
s = {'files': len(files), 'changed': len(rows)}
for t in run3.BIN:
    ok = [r for r in rows if 'error' not in r[t]]
    s[t] = {'read': len(ok), 'errors': len(rows) - len(ok), 'plain hits': sum(r[t]['plain'] for r in ok), 'added': sum(len(r[t]['added']) for r in ok), 'lost': sum(len(r[t]['lost']) for r in ok)}
json.dump({'summary': s, 'rows': [r for r in rows if any(r[t].get('error') or r[t].get('added') or r[t].get('lost') for t in run3.BIN)]}, open('results/decimal-cost.json', 'w'), indent=1)
print(json.dumps(s))
