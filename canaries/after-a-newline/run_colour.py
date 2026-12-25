"""python3 run_colour.py SCANDIR [OUT.json]   Keys after a terminal colour code, and the same file after one sed line."""
import os, subprocess, sys
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__)) + '/results-colour.json']
import run
E = '\x1b'; END = E + '[m' + E + '[K'
FR = {'grepK': lambda k: 'total 3\n' + '\n'.join(f'{E}[01;31m{E}[K{p}{END}' for p in k) + '\nend\n',
      'logm':  lambda k: 'total 3\n' + '\n'.join(f'{E}[32m{p}{E}[0m' for p in k) + '\nend\n'}
FR['sed'] = FR['grepK']
def cell(a):
    t, k, f, i = a; d = f'{run.W}/{t}-{k}-{f}-{i}'; os.makedirs(d)
    s = FR[f](getattr(run, k)(run.random.Random(f'{k}{i}'))).encode()
    if f == 'sed': s = subprocess.run(['sed', r's/\x1b\[[0-9;]*[A-Za-z]/\n/g'], input=s, stdout=subprocess.PIPE, check=True).stdout
    open(d + '/out.txt', 'wb').write(s)
    try: n, why = run.g[run.TOOLS[t]](d)
    except Exception as e: n, why = None, repr(e)[:200]
    return a, n, why
if __name__ == '__main__':
    jobs = [(t, k, f, i) for t in run.TOOLS for k in run.KINDS for f in FR for i in range(3)]
    with run.cf.ThreadPoolExecutor(2) as ex: rows = list(ex.map(cell, jobs))
    R = {a: (n, w) for a, n, w in rows}; print(' ' * 12, *(f'{f:6}' for f in FR), ' (github, aws, stripe, anthropic)')
    for t in run.TOOLS:
        print(f'{t:12}', *(''.join('?' if any(R[t, k, f, i][0] is None for i in range(3)) else 'y' if sum(R[t, k, f, i][0] > 0 for i in range(3)) >= 2 else 'n' for k in run.KINDS).ljust(6) for f in FR))
    run.json.dump([dict(tool=a[0], kind=a[1], frame=a[2], key=a[3], n=n, rules=w) for a, n, w in rows], open(run.OUT, 'w'), indent=0)
