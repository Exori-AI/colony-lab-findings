"""run.py DRESSDIR SCANDIR OUT.json [tool ...]: each dressing in its own git folder, each scanner on the folder. Reuses the scanner calls in utf16-secrets/run.py.
SCANDIR holds bin/, venv/ and npm/ (utf16-secrets/get.sh). Prints as it goes: y found, n nothing, ? error."""
import json, os, shutil, subprocess, sys, tempfile
D, S, OUT = sys.argv[1:4]
src = open(os.path.join(S, 'run.py')).read().rsplit('\nmain()', 1)[0]
g = {'__file__': os.path.join(os.path.abspath(S), 'run.py'), '__name__': 'scan'}; exec(compile(src, 'run.py', 'exec'), g)
from PREDICTION import FILES, GUESS
W = tempfile.mkdtemp(dir='/var/tmp'); g['git_secrets_setup'](); rows = {}
for f in FILES:
    d = os.path.join(W, f); os.makedirs(d); shutil.copy(os.path.join(D, f), d)
    for c in (['init', '-q'], ['add', '-A', '-f'], ['-c', 'user.name=x', '-c', 'user.email=x@example.com', 'commit', '-qm', 'x']): subprocess.run(['git', *c], cwd=d, check=True)
for t, guess in GUESS.items():
    if t == 'keyscan' or (sys.argv[4:] and t not in sys.argv[4:]): continue
    fn = g.get(t + '_files') or g[t]; rows[t] = {}
    for f in FILES:
        try: n, why = fn(os.path.join(W, f))
        except Exception as e: n, why = None, repr(e)[:200]
        rows[t][f] = dict(n=n, why=why)
    got = ['?' if rows[t][f]['n'] is None else 'y' if rows[t][f]['n'] else 'n' for f in FILES]
    print(f'{t:15}', ' '.join(got), '| wrong:', [f for f, a, b in zip(FILES, got, guess.split()) if a != b], flush=True)
    json.dump(rows, open(OUT, 'w'), indent=1)
