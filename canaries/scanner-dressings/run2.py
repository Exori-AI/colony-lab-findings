"""run2.py DRESSDIR SCANDIR OUT.json: checks PREDICTION2.py. The zip comment on every scanner's folder scan, then the git scan of the three tools that have a separate one."""
import json, os, shutil, subprocess, sys, tempfile
D, S, OUT = sys.argv[1:4]
src = open(os.path.join(S, 'run.py')).read().rsplit('\nmain()', 1)[0]
g = {'__file__': os.path.join(os.path.abspath(S), 'run.py'), '__name__': 'scan'}; exec(compile(src, 'run.py', 'exec'), g)
from PREDICTION2 import COMMENT, FILES, HISTORY
W = tempfile.mkdtemp(dir='/var/tmp'); g['git_secrets_setup'](); out = {'comment': {}, 'history': {}}
for f in FILES:
    d = os.path.join(W, f); os.makedirs(d); shutil.copy(os.path.join(D, f), d)
    for c in (['init', '-q'], ['add', '-A', '-f'], ['-c', 'user.name=x', '-c', 'user.email=x@example.com', 'commit', '-qm', 'x']): subprocess.run(['git', *c], cwd=d, check=True)
def ask(fn, f):
    try: n, why = fn(os.path.join(W, f))
    except Exception as e: n, why = None, repr(e)[:200]
    return dict(n=n, why=why)
yn = lambda r: '?' if r['n'] is None else 'y' if r['n'] else 'n'
for t in HISTORY:
    r = out['history'][t] = {f: ask(g[t + '_git'], f) for f in FILES}
    print(f'{t:15}', ' '.join(map(yn, r.values())), '| wrong:', [f for f, v in zip(FILES, HISTORY[t].split()) if v != 'K' and v != yn(r[f])], flush=True)
    json.dump(out, open(OUT, 'w'), indent=1)
for t, v in COMMENT.items():
    if t == 'keyscan': continue
    r = out['comment'][t] = ask(g.get(t + '_files') or g[t], 'comment.zip')
    print(f'{t:15} zip comment', yn(r), 'guess', v, r['why'], flush=True); json.dump(out, open(OUT, 'w'), indent=1)
