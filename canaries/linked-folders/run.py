"""run.py BIN OUT.json: what do secret scanners do with a link to a folder?
BIN is the folder utf16-secrets/get.sh fills. One fake GitHub token (scanner-dressings/dress.py), five small folders, default settings:
  folder         the token is in proj/logs/app.log, a real folder    control: must be found
  linked-folder  proj/logs is a link to a folder next to proj
  linked-file    proj/app.log is a link to a file next to proj
  link-by-name   as linked-folder, but the scanner is given proj/logs itself
  clean          proj/ok.txt only                                    control: must be silent
  link-slash     as link-by-name, with a / at the end (--follow run only, no guesses made)
run.py BIN OUT.json --follow: the three tools that have an option for following links, with it on. Added after the first run; no guesses.
found = the token's own text or a finding in the output. says = the output has the link's name, "symlink" or "symbolic link" in it."""
import glob, json, os, re, subprocess, sys, tempfile
from PREDICTION import CASES, FOUND, SAYS_SO   # ours, before the other folder's file of the same name is on the path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scanner-dressings'))
from dress import token
FOLLOW = {'gitleaks': ['--follow-symlinks'], 'betterleaks': ['--follow-symlinks'], 'trufflehog': ['--max-symlink-depth=5']} if '--follow' in sys.argv else {}
if FOLLOW: CASES = CASES + ['link-slash']
B, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]; W = tempfile.mkdtemp(dir='/var/tmp'); T = token()
HOME = '/var/tmp/scanhome'; os.makedirs(HOME, exist_ok=True)
def b(pat): return sorted(p for p in glob.glob(os.path.join(B, pat), recursive=True) if os.path.isfile(p))[0]
def write(p, s): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def target(case):
    d = os.path.join(W, case); p = os.path.join(d, 'proj'); write(os.path.join(p, 'ok.txt'), 'nothing here\n')
    if case != 'clean': write(os.path.join(p if case == 'folder' else d, 'logs' if case == 'folder' else 'outside', 'app.log'), f'GREETING={T}\n')
    if case in ('linked-folder', 'link-by-name', 'link-slash'): os.symlink('../outside', os.path.join(p, 'logs'))
    if case == 'linked-file': os.symlink('../outside/app.log', os.path.join(p, 'app.log'))
    return {'link-by-name': os.path.join(p, 'logs'), 'link-slash': os.path.join(p, 'logs', '')}.get(case, p)
def commands(tool, t):
    ds = tempfile.mktemp(dir=W)
    return {
        'gitleaks': [[b('gitleaks/gitleaks'), 'dir', t, '--no-banner', '-v']],
        'betterleaks': [[b('betterleaks/betterleaks'), t, '--no-banner']],
        'trufflehog': [[b('trufflehog/trufflehog'), 'filesystem', t, '--no-verification', '--no-update']],
        'noseyparker': [[b('noseyparker/bin/noseyparker'), 'scan', '-d', ds, t], [b('noseyparker/bin/noseyparker'), 'report', '-d', ds]],
        'kingfisher': [[b('kingfisher/kingfisher'), 'scan', t, '--no-validate', '--no-update-check']],
        'ripsecrets': [[b('ripsecrets/**/ripsecrets'), t]],
    }[tool]
rows = {}; where = {c: target(c) for c in CASES}
for tool in FOLLOW or FOUND:
    rows[tool] = {}
    for c in CASES:
        out, rc = '', []
        for cmd in commands(tool, where[c]):
            cmd = cmd + FOLLOW.get(tool, [])
            r = subprocess.run(cmd, cwd=W, env=dict(os.environ, HOME=HOME, NO_COLOR='1'), capture_output=True, text=True, errors='replace', timeout=120, stdin=subprocess.DEVNULL)
            out += r.stdout + r.stderr; rc.append(r.returncode)
        out = out.replace(W, 'W'); body = out.replace(os.path.relpath(where[c], W), 'TARGET')
        link = {'linked-folder': r'/logs\b', 'linked-file': r'/app\.log\b'}.get(c)
        rows[tool][c] = dict(found=T[4:24] in out, exit=rc, says=bool(re.search(r'sym(bolic )?link' + (f'|{link}' if link else ''), body, re.I)), out=out.replace(T, 'TOKEN')[-1500:])
    r = rows[tool]; got = ['y' if r[c]['found'] else 'n' for c in CASES]
    if FOLLOW:
        print(f'{tool:12}', *(f"{c}={g}" for c, g in zip(CASES, got)), FOLLOW[tool]); continue
    says = 'y' if any(r[c]['says'] and not r[c]['found'] for c in ('linked-folder', 'linked-file')) else 'n'
    print(f'{tool:12}', *got, '| exit', [r[c]['exit'][-1] for c in CASES], '| says so', says,
          '| wrong:', [c for c, a, g in zip(CASES, got, FOUND[tool].split()) if a != g] + ['says so'] * (says != SAYS_SO[tool]), flush=True)
json.dump(rows, open(OUT, 'w'), indent=1)
