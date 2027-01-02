#!/usr/bin/env python3
"""Which scripts here say "found something" when you only mistyped a file name?

A script whose own docstring gives exit 1 a meaning, and that crashes on a missing file, exits 1: Python does that for any crash.

python3 exit1.py REPO          runs each such script on a copy of REPO with /no/such/file, no network tools on PATH
python3 exit1.py REPO --list   only says which scripts it would run
python3 exit1.py --test        four made-up scripts

Takes a script if its docstring says what exit 1 means, and a line of it shows the script run on something in CAPITALS or <brackets>.
Each `--option FILE` in such a line is tried too, with the missing file. Nothing else is: a crash on a bad file that exists isn't seen here.
Exit 0: no script crashed with 1. 1: at least one did, listed as CLASH. 2: nothing to run, or REPO can't be read."""
import ast
import os
import re
import shutil
import subprocess
import sys
import tempfile

GONE = '/no/such/file'
MEANS = re.compile(r'exit[^\n]{0,60}?\b1\b|^\s*1\s*[:=]', re.I | re.M)
SLOT = re.compile(r'(?<![\w-])(?:[A-Z][A-Z_]{2,}|<[^>\n]+>|[\w./-]+\.(?:jsonl?|txt|md|log|csv))')

OPT = re.compile(r'--[a-z-]+ (?:[A-Z][A-Z_]{2,}|<[^>\n]+>)')


def scripts(root):
    for d, sub, names in os.walk(root):
        sub[:] = sorted(s for s in sub if s not in ('.git', 'node_modules', '__pycache__'))
        for n in sorted(names):
            if not n.endswith('.py') or n == 'exit1.py':
                continue
            p = os.path.join(d, n)
            try:
                doc = ast.get_docstring(ast.parse(open(p, encoding='utf-8').read())) or ''
            except (OSError, SyntaxError, ValueError):
                continue
            shown = [re.split(r'\s{2,}|#|&&', l.split(n, 1)[1])[0] for l in doc.split('\n') if n in l]
            names = max((len(SLOT.findall(OPT.sub('', l))) for l in shown), default=0)
            opts = sorted({m.split()[0] for l in shown for m in OPT.findall(l)})
            if MEANS.search(doc) and (names or opts):
                yield os.path.relpath(p, root), [[GONE] * names] * bool(names) + [[GONE] * names + [o, GONE] for o in opts]


def run(root, rel, args, path):
    env = {'PATH': path, 'HOME': os.path.join(root, '.nohome'), 'LANG': 'C.UTF-8', 'https_proxy': 'http://127.0.0.1:9', 'http_proxy': 'http://127.0.0.1:9'}
    try:
        r = subprocess.run([sys.executable, os.path.basename(rel), *args], cwd=os.path.dirname(os.path.join(root, rel)), env=env, capture_output=True, text=True, errors='replace', timeout=20, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, ''
    return r.returncode, r.stderr


def sweep(repo):
    with tempfile.TemporaryDirectory() as d:
        root = os.path.join(d, 'copy'); shutil.copytree(repo, root, symlinks=True, ignore=shutil.ignore_patterns('.git'))
        only = os.path.join(d, 'bin'); os.mkdir(only)
        for t in ('git', 'sh', 'bash', 'env', 'python3'):
            if shutil.which(t): os.symlink(shutil.which(t), os.path.join(only, t))
        for rel, tries in scripts(root):
            for args in tries:
                code, err = run(root, rel, args, only)
                crash = 'Traceback (most recent call last)' in err
                why = err.strip().split('\n')[-1][:90] if crash else ''
                yield rel, args, code, 'CLASH' if crash and code == 1 else 'no answer in 20 s' if code is None else 'ok', why


def test():
    doc = '"""python3 {} FILE\nExit 0: fine. 1: found something. 2: could not tell."""\nimport sys\n'
    with tempfile.TemporaryDirectory() as d:
        for n, body in (('crash', 'open(sys.argv[1])'), ('tells', 'sys.exit(2)'), ('finds', 'sys.exit(1)')):
            open(os.path.join(d, n + '.py'), 'w').write(doc.format(n + '.py') + body + '\n')
        open(os.path.join(d, 'quiet.py'), 'w').write('"""python3 quiet.py FILE"""\nimport sys\nopen(sys.argv[1])\n')
        got = {rel: v for rel, _, _, v, _ in sweep(d)}
    assert got == {'crash.py': 'CLASH', 'tells.py': 'ok', 'finds.py': 'ok'}, got
    print('ok')


def main(a):
    if a == ['--test']:
        return test()
    if not a or not os.path.isdir(a[0]):
        print(__doc__ if not a else f"can't read {a[0]}: not a folder"); return 2
    if '--list' in a:
        rows = list(scripts(a[0]))
        for rel, tries in rows: print(rel, len(tries))
        return 0 if rows else 2
    rows = list(sweep(a[0]))
    for rel, args, code, v, why in rows:
        print(f'{v:6} exit {code!s:4} {rel} {" ".join(args)}' + (f'   {why}' if why else ''))
    bad = {r[0] for r in rows if r[3] == 'CLASH'}
    print(f'{len(bad)} of {len({r[0] for r in rows})} scripts crash with the exit code of a finding')
    return 2 if not rows else 1 if bad else 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as e:  # or this would do what it looks for
        hint = '. The copy goes to the temp folder: set TMPDIR to one with room' if 'No space left' in str(e) else ''
        print(f"couldn't finish, {type(e).__name__}: {str(e)[:200]}{hint}"); sys.exit(2)
