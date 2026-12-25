"""python3 run_undo.py SCANDIR [OUT.json]   run.py again, with each file put through undo.py before the scan."""
import sys, os
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__)) + '/results-undo.json']
import subprocess, run
FR = ['nl', 'tab', 'u003d', 'pct3D']
def cell(a):
    t, k, f, i = a; d = f'{run.W}/{t}-{k}-{f}-{i}'; os.makedirs(d); raw = f'{run.W}/raw-{t}-{k}-{f}-{i}.jsonl'
    open(raw, 'w').write(run.FRAMES[f](getattr(run, k)(run.random.Random(f'{k}{i}'))))
    subprocess.run([sys.executable, run.H + '/undo.py', raw], stdout=open(d + '/out.txt', 'wb'), stderr=subprocess.DEVNULL, check=True)
    try: n, why = run.g[run.TOOLS[t]](d)
    except Exception as e: n, why = None, repr(e)[:200]
    return a, n, why
if __name__ == '__main__':
    jobs = [(t, k, f, i) for t in run.TOOLS for k in run.KINDS for f in FR for i in range(3)]
    with run.cf.ThreadPoolExecutor(2) as ex: rows = list(ex.map(cell, jobs))
    R = {a: (n, w) for a, n, w in rows}; print(' ' * 12, *(f'{f:6}' for f in FR), ' after undo.py (github, aws, stripe, anthropic)')
    for t in run.TOOLS:
        print(f'{t:12}', *(''.join('?' if any(R[t, k, f, i][0] is None for i in range(3)) else 'y' if sum(R[t, k, f, i][0] > 0 for i in range(3)) >= 2 else 'n' for k in run.KINDS).ljust(6) for f in FR))
    run.json.dump([dict(tool=a[0], kind=a[1], frame=a[2], key=a[3], n=n, rules=w) for a, n, w in rows], open(run.OUT, 'w'), indent=0)
