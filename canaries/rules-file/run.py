"""python3 run.py utf8 [utf16-mark utf16 e9]   What does a scanner say when it can't read its own rules file?
Each tool gets one extra rule (ACME-INTERNAL- and six digits), saved in the given encoding, and a plain text file that breaks it.
found  = it reported the string
said   = it didn't, but it left with an error code or printed something about it
silent = it didn't, exit code as for a clean folder, and the output is the same as for a clean folder
ASCII=1 takes the é out of the word lists, ONLY=a,b runs some tools, OUT=file names the results."""
import json, os, re, shutil, subprocess, sys, tempfile
B = os.environ.get('BIN', os.path.expanduser('~/bin')) + '/'; RG = os.environ.get('RG', 'rg')
W = 'ACME-INTERNAL-[0-9]{6}'
TOML = f'title = "acme"\n# the café rule\n[[rules]]\nid = "acme-internal"\ndescription = "acme"\nregex = \'\'\'{W}\'\'\'\n'
KF = f'rules:\n# the café rule\n  - name: acme internal\n    id: acme.internal.1\n    pattern: "({W})"\n    min_entropy: 0\n    confidence: low\n    examples:\n      - ACME-INTERNAL-481516\n'
NP = f'rules:\n# the café rule\n  - name: acme internal\n    id: acme.internal.1\n    pattern: "({W})"\n    examples:\n      - ACME-INTERNAL-481516\n'
TH = f'# the café rule\ndetectors:\n  - name: acme\n    keywords:\n      - ACME-INTERNAL\n    regex:\n      acme: "({W})"\n'
LIST = f'café-[0-9]+\n{W}\n'
if os.environ.get('ASCII'): LIST = f'coffee-[0-9]+\n{W}\n'
ENC = {'utf8': lambda s: s.encode(), 'utf16-mark': lambda s: b'\xff\xfe' + s.encode('utf-16le'), 'utf16': lambda s: s.encode('utf-16le'), 'e9': lambda s: s.encode('latin-1')}
HOME = tempfile.mkdtemp(prefix='home-', dir='/var/tmp')
def sh(c, d):
    p = subprocess.run(c, cwd=d, env=dict(os.environ, HOME=HOME, NO_COLOR='1', LC_ALL='C.UTF-8', PATH=B + 'git-secrets:' + os.environ['PATH']), capture_output=True, text=True, errors='replace', timeout=300, stdin=subprocess.DEVNULL)
    return p.returncode, (p.stdout + p.stderr).replace(B, "bin/")
def gitsecrets(r, d):
    sh(['git', 'init', '-q'], d); sh(['git', 'add', '-A'], d); sh(['git', 'secrets', '--add-provider', '--', 'cat', r], d)
    return sh(['git', 'secrets', '--scan'], d)
def nosey(r, d):
    s = tempfile.mktemp(dir='/var/tmp'); a = sh([B + 'noseyparker/bin/noseyparker', 'scan', '-d', s, '--rules-path', r, '--ruleset', 'all', '--progress', 'never', '.'], d)
    b = sh([B + 'noseyparker/bin/noseyparker', 'report', '-d', s], d); shutil.rmtree(s, ignore_errors=True); return a[0] or b[0], a[1] + b[1]
T = {
 'Gitleaks': (TOML, 'toml', lambda r, d: sh([B + 'gitleaks/gitleaks', 'dir', '.', '--no-banner', '-v', '-c', r], d)),
 'Betterleaks': (TOML, 'toml', lambda r, d: sh([B + 'betterleaks/betterleaks', '.', '--no-banner', '-v', '-c', r], d)),
 'TruffleHog': (TH, 'yaml', lambda r, d: sh([B + 'trufflehog/trufflehog', 'filesystem', '.', '--no-verification', '--no-update', '--config', r], d)),
 'Kingfisher': (KF, 'yml', lambda r, d: sh([B + 'kingfisher/kingfisher', 'scan', '.', '--no-validate', '--no-update-check', '--confidence', 'low', '--rules-path', r], d)),
 'Nosey Parker': (NP, 'yml', nosey),
 'git-secrets': (LIST, 'txt', gitsecrets),
 'GNU grep -f': (LIST, 'txt', lambda r, d: sh(['/usr/bin/grep', '-rE', '-f', r, '.'], d)),
 'ripgrep -f': (LIST, 'txt', lambda r, d: sh([RG, '-f', r, '.'], d)),
}
def norm(o): return re.sub(r'\d[\d.:TZ-]*|/var/tmp/\S+|[a-z]*µ?m?s\b', '#', o)
def one(tool, enc, dirty=True):
    text, ext, f = T[tool]; w = tempfile.mkdtemp(prefix='w-', dir='/var/tmp'); d = w + '/repo'; os.mkdir(d)
    open(d + '/notes.txt', 'w').write('ship ' + ('ACME-INTERNAL-481516' if dirty else 'it on monday') + ' today\n')
    r = f'{w}/rules.{ext}'; open(r, 'wb').write(ENC[enc](text)); rc, o = f(r, d); shutil.rmtree(w); return rc, o
if __name__ == '__main__':
    out = {}
    for tool in os.environ.get('ONLY', ','.join(T)).split(','):
        clean = one(tool, 'utf8', False)
        for e in sys.argv[1:]:
            rc, o = one(tool, e)
            v = 'found' if '481516' in o else 'silent' if rc == clean[0] and norm(o) == norm(clean[1]) else 'said'
            out[f'{tool} | {e}'] = dict(verdict=v, rc=rc, clean_rc=clean[0], output=o[-1200:], clean_output=clean[1][-600:]); print(f'{tool:14}{e:12}{v:8} rc {rc} (clean {clean[0]})', flush=True)
    if len(sys.argv) > 2: json.dump(out, open(os.environ.get('OUT', 'results.json'), 'w'), indent=1)
    else: json.dump(out, open('/tmp/control.json', 'w'), indent=1)
