"""python3 run.py SCANDIR [OUT.json]   SCANDIR holds bin/ (utf16-secrets/get.sh). Every key is random and was never issued.
Live checks of keys are off (the calls come from utf16-secrets/run.py). y = found in at least 2 of 3, n = not, ? = an error."""
import concurrent.futures as cf, json, os, random, string, sys, tempfile, zlib
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(sys.argv[1]); OUT = sys.argv[2] if len(sys.argv) > 2 else H + '/results.json'
src = open(H + '/../utf16-secrets/run.py').read().rsplit('\nmain()', 1)[0]
g = {'__file__': S + '/run.py', '__name__': 'scan'}; exec(compile(src, 'run.py', 'exec'), g)
from PREDICTION import KINDS, NL
AN = string.digits + string.ascii_uppercase + string.ascii_lowercase
def pick(r, a, n): return ''.join(r.choice(a) for _ in range(n))
def github(r):   # with the checksum real tokens end in
    b = pick(r, AN, 30); n = zlib.crc32(b.encode()); c = ''
    for _ in range(6): n, m = divmod(n, 62); c = AN[m] + c
    return ['gh' + 'p_' + b + c]
def aws(r): return ['AK' + 'IA' + pick(r, string.ascii_uppercase + '234567', 16), pick(r, AN + '+/', 40)]
def stripe(r): return ['sk' + '_live_' + pick(r, AN, 24)]
def anthropic(r): return ['sk' + '-ant-api03-' + pick(r, AN + '_-', 93) + 'AA']
def js(s): return '{"type": "tool_result", "content": "' + s + '"}\n'
FRAMES = {   # sep goes before each part of the key and after the last one
    'line':  lambda k: 'total 3\n' + '\n'.join(k) + '\nend\n',
    'json':  lambda k: ''.join(js(p) for p in k),
    'nl':    lambda k: js('total 3\\n' + '\\n'.join(k) + '\\nend'),
    'tab':   lambda k: js('total 3\\t' + '\\t'.join(k) + '\\tend'),
    'u003d': lambda k: js('total 3\\u003d' + '\\u003d'.join(k) + '\\u0026end'),
    'pct3D': lambda k: js('total 3%3D' + '%3D'.join(k) + '%26end'),
    'none':  lambda k: js('total 3\\nnothing here\\nend'),   # must stay quiet
}
TOOLS = {'gitleaks': 'gitleaks_files', 'betterleaks': 'betterleaks_files', 'trufflehog': 'trufflehog_files', 'noseyparker': 'noseyparker', 'kingfisher': 'kingfisher', 'ripsecrets': 'ripsecrets'}
W = tempfile.mkdtemp(dir='/var/tmp')
def cell(a):
    t, k, f, i = a; d = f'{W}/{t}-{k}-{f}-{i}'; os.makedirs(d)
    open(d + ('/out.txt' if f == 'line' else '/out.jsonl'), 'w').write(FRAMES[f](globals()[k](random.Random(f'{k}{i}'))))
    try: n, why = g[TOOLS[t]](d)
    except Exception as e: n, why = None, repr(e)[:200]
    return a, n, why
if __name__ == '__main__':
    g['sh']([g['B'] + 'kingfisher/kingfisher', 'scan', H, '--no-validate', '--no-update-check'], W)   # fills its rule cache once
    jobs = [(t, k, f, i) for t in TOOLS for k in KINDS for f in FRAMES for i in range(3)]
    with cf.ThreadPoolExecutor(2) as ex: rows = list(ex.map(cell, jobs))
    R = {a: (n, w) for a, n, w in rows}; print(' ' * 12, *(f'{f:6}' for f in FRAMES), ' (github, aws, stripe, anthropic)')
    for t in TOOLS:
        got = {f: ''.join('?' if any(R[t, k, f, i][0] is None for i in range(3)) else 'y' if sum(R[t, k, f, i][0] > 0 for i in range(3)) >= 2 else 'n' for k in KINDS) for f in FRAMES}
        print(f'{t:12}', *(f'{got[f]:6}' for f in FRAMES), ' nl guessed', NL[t], '' if got['nl'] == NL[t] else '<- wrong')
    json.dump([dict(tool=a[0], kind=a[1], frame=a[2], key=a[3], n=n, rules=w) for a, n, w in rows], open(OUT, 'w'), indent=0)
