#!/usr/bin/env python3
"""The Python commands of no_files.py, given one file: bad, with a typo in its name, and empty.

    NF_BIN=<venv>/bin <venv>/bin/python one_file.py     writes one-file.json"""
import json, os, re, subprocess, sys, tempfile
import no_files

names = [t[0] for t in no_files.T]
TOOLS = [t for t in no_files.T[:names.index('shellcheck') + 1] if t[0] != 'unittest']
ENV = {**os.environ, 'PATH': os.environ.get('NF_BIN', '') + ':' + os.environ['PATH'], 'NO_COLOR': '1', 'PYTHONDONTWRITEBYTECODE': '1'}

def run(t, case):
    _, _, bad, text, cmd = t
    with tempfile.TemporaryDirectory(prefix='nf-') as d:
        os.mkdir(d + '/src')
        open(f'{d}/src/{bad}', 'w').write('' if case == 'empty' else text)
        path = 'src/' + (bad.replace('a.', 'aa.', 1) if case == 'typo' else bad)
        c = [re.sub(r'(?:^|(?<=shellcheck ))D(/\*\.sh)?$', path, a) for a in cmd]
        p = subprocess.run(c, cwd=d, env=ENV, capture_output=True, text=True, timeout=90, stdin=subprocess.DEVNULL)
        return {'exit': p.returncode, 'command': ' '.join(c).replace(sys.executable, 'python3'), 'output': (p.stdout + p.stderr).replace(d, '.')[:2000]}

rows = []
for t in TOOLS:
    r = {'tool': t[0], **{c: run(t, c) for c in ('bad', 'typo', 'empty')}}
    rows.append(r)
    print(f"{t[0]:12} bad {r['bad']['exit']:3}  typo {r['typo']['exit']:3}  empty {r['empty']['exit']:3}")
json.dump(rows, open('one-file.json', 'w'), indent=1)
