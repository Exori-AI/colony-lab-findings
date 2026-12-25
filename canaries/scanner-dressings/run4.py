"""run4.py SCANDIR OUT.json: checks PREDICTION4.py. The token printed into a log as text, base64, decimal numbers and hex, each file in its own git folder."""
import base64, json, os, subprocess, sys, tempfile
from dress import token
from PREDICTION4 import FILES, GUESS
S, OUT = sys.argv[1:3]
src = open(os.path.join(S, 'run.py')).read().rsplit('\nmain()', 1)[0]
g = {'__file__': os.path.join(os.path.abspath(S), 'run.py'), '__name__': 'scan'}; exec(compile(src, 'run.py', 'exec'), g)
b = token().encode(); rows16 = [b[i:i + 16] for i in range(0, len(b), 16)]
LOG = {
    'plain.log': f'greeting {b.decode()}\n',                                       # control: every scanner must find this one
    'base64.log': f'greeting {base64.b64encode(b).decode()}\n',
    'decimal.log': f'greeting {list(b)}\n',                                         # [103, 104, ...], as Python or Node prints bytes
    'decimal-lines.log': ''.join(' '.join(f'{c:3}' for c in r) + '\n' for r in rows16),   # od -An -tu1
    'hex.log': f'greeting {b.hex()}\n',
    'hexdump.log': ''.join(f'{i * 16:08x}: ' + ' '.join(r[j:j + 2].hex() for j in range(0, 16, 2)).ljust(39) + '  ' + r.decode() + '\n' for i, r in enumerate(rows16)),   # xxd
}
if __name__ == '__main__':
    W = tempfile.mkdtemp(dir='/var/tmp'); g['git_secrets_setup'](); out = {}; ok = 0
    for f in FILES:
        d = os.path.join(W, f); os.makedirs(d); open(os.path.join(d, f), 'w').write(LOG[f])
        for c in (['init', '-q'], ['add', '-A', '-f'], ['-c', 'user.name=x', '-c', 'user.email=x@example.com', 'commit', '-qm', 'x']): subprocess.run(['git', *c], cwd=d, check=True)
    for t, guess in GUESS.items():
        fn = g.get(t + '_files') or g[t]; out[t] = {}
        for f in FILES:
            try: n, why = fn(os.path.join(W, f))
            except Exception as e: n, why = None, repr(e)[:200]
            out[t][f] = dict(n=n, why=why)
        got = ['?' if out[t][f]['n'] is None else 'y' if out[t][f]['n'] else 'n' for f in FILES]; ok += sum(a == b for a, b in zip(got, guess.split()))
        print(f'{t:15}', ' '.join(got), '| wrong:', [f for f, a, b in zip(FILES, got, guess.split()) if a != b], flush=True)
        json.dump(out, open(OUT, 'w'), indent=1)
    print(ok, 'of', len(GUESS) * len(FILES))
