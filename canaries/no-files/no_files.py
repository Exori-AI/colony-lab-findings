#!/usr/bin/env python3
"""Point a checker at a folder with nothing in it to check, and at a folder that isn't there. Does it pass?

    python3 no_files.py              run every tool found, print the table, write result.json
    python3 no_files.py eslint mypy  only these

Three runs per tool, each in a fresh folder:
    bad     src/ has one file the tool should complain about. If it passes, the tool isn't judged.
    empty   src/ is there and holds only .gitkeep (the files were moved)
    gone    the command says srcc/ and there is no such folder (a typo)
Verdict: FAILS (exit code not 0), PASSES, SAYS (exit 0, and the output says that nothing was found or counts 0),
PASSES, SILENT (exit 0 and no word about it). SAYS is by a pattern, so every output is kept in result.json to be read."""
import json, os, re, shutil, subprocess, sys, tempfile

PY = os.environ.get('NF_PY', '/var/tmp/nf/py'); JS = os.environ.get('NF_JS', '/var/tmp/nf/js/node_modules/.bin')
M = [sys.executable, '-m']
ESL = "module.exports=[{rules:{'no-undef':'error'}}]\n"
TEST = "const t=require('node:test');t('x',()=>{throw new Error('x')})\n"
# name, files besides the bad one, bad file, its text, command; D is the folder. No shell: a pattern reaches the tool as written.
T = [
 ('pytest', {}, 'test_a.py', 'def test_a():\n    assert 0\n', M + ['pytest', 'D']),
 ('unittest', {}, 'test_a.py', 'import unittest\nclass A(unittest.TestCase):\n    def test_a(self):\n        self.fail()\n', M + ['unittest', 'discover', '-s', 'D']),
 ('compileall', {}, 'a.py', 'def (\n', M + ['compileall', 'D']),
 ('ruff check', {}, 'a.py', 'import os\n', ['ruff', 'check', 'D']),
 ('ruff format', {}, 'a.py', 'x  =  1\n', ['ruff', 'format', '--check', 'D']),
 ('black', {}, 'a.py', 'x  =  1\n', M + ['black', '--check', 'D']),
 ('isort', {}, 'a.py', 'import sys\nimport os\n', M + ['isort', '--check', 'D']),
 ('mypy', {}, 'a.py', 'x: int = "a"\n', M + ['mypy', 'D']),
 ('flake8', {}, 'a.py', 'import os\n', M + ['flake8', 'D']),
 ('pylint', {}, 'a.py', 'import os\n', M + ['pylint', '--recursive=y', 'D']),
 ('bandit', {}, 'a.py', 'import subprocess\nsubprocess.call("ls", shell=True)\n', M + ['bandit', '-r', 'D']),
 ('vulture', {}, 'a.py', 'import os\n', M + ['vulture', 'D']),
 ('pydocstyle', {}, 'a.py', 'def f():\n    pass\n', M + ['pydocstyle', 'D']),
 ('interrogate', {}, 'a.py', 'def f():\n    pass\n', ['interrogate', '-f', '100', 'D']),
 ('yamllint', {}, 'a.yaml', 'a: 1\na: 2\n', M + ['yamllint', 'D']),
 ('codespell', {}, 'a.txt', 'recieve\n', ['codespell', 'D']),
 ('djlint', {}, 'a.html', '<img src="x">\n', M + ['djlint', 'D', '--lint']),
 ('sqlfluff', {}, 'a.sql', 'SELECT a  from b\n', M + ['sqlfluff', 'lint', '--dialect', 'ansi', 'D']),
 ('shellcheck', {}, 'a.sh', '#!/bin/sh\necho $1\n', ['sh', '-c', 'shellcheck D/*.sh']),
 ('eslint', {'eslint.config.js': ESL}, 'a.js', 'foo()\n', ['eslint', 'D']),
 ('standard', {}, 'a.js', 'foo();\n', ['standard', 'D/**/*.js']),
 ('jshint', {}, 'a.js', 'var a = \n', ['jshint', 'D']),
 ('oxlint', {}, 'a.js', 'debugger\n', ['oxlint', '-D', 'no-debugger', 'D']),
 ('biome', {}, 'a.js', 'debugger\n', ['biome', 'lint', 'D']),
 ('prettier', {}, 'a.js', 'x  =  1\n', ['prettier', '--check', 'D']),
 ('tsc', {'tsconfig.json': '{"compilerOptions":{"noEmit":true},"include":["D"]}'}, 'a.ts', 'const x: number = "a"\n', ['tsc', '-p', '.']),
 ('stylelint', {'.stylelintrc.json': '{"rules":{"block-no-empty":true}}'}, 'a.css', 'a {}\n', ['stylelint', 'D/**/*.css']),
 ('htmlhint', {}, 'a.html', '<p>\n', ['htmlhint', 'D/**/*.html']),
 ('markdownlint-cli', {}, 'a.md', '# a\n# b\n', ['markdownlint', 'D/**/*.md']),
 ('markdownlint-cli2', {}, 'a.md', '# a\n# b\n', ['markdownlint-cli2', 'D/**/*.md']),
 ('cspell', {}, 'a.txt', 'recieve\n', ['cspell', 'D/**']),
 ('jest', {'package.json': '{}'}, 'a.test.js', "test('x',()=>{throw 1})\n", ['jest', 'D']),
 ('mocha', {'package.json': '{}'}, 'a.js', "it('x',()=>{throw new Error('x')})\n", ['mocha', 'D']),
 ('ava', {'package.json': '{"type":"module"}'}, 'a.test.js', "import t from 'ava';t('x',a=>a.fail())\n", ['ava', 'D/**/*.test.js']),
 ('vitest', {'package.json': '{}'}, 'a.test.js', "import {test} from 'vitest';test('x',()=>{throw new Error('x')})\n", ['vitest', 'run', 'D']),
 ('node --test', {}, 'a.test.js', TEST, ['node', '--test', 'D/**/*.test.js']),
]
SAYS = re.compile(r"\bno\b[^\n]{0,40}\b(files?|tests?|inputs?|modules?|matching)\b|\b(0|zero) (files?|tests?|file\(s\)|source)|\b(files?|tests?|lines of code)[^\n\d]{0,20}\b0\b|"
                  r"not? (exist|found)|no such|cannot find|could not|can't (open|list|find)|nothing to|didn't match|not match", re.I)

def run(t, case):
    name, extra, bad, text, cmd = t; d = tempfile.mkdtemp(prefix='nf-'); D = 'srcc' if case == 'gone' else 'src'
    try:
        os.mkdir(d + '/src'); open(d + '/src/.gitkeep', 'w').close()
        for f, s in extra.items(): open(f'{d}/{f}', 'w').write(s.replace('"D"', f'"{D}"'))
        if name in ('jest', 'mocha', 'ava', 'vitest'): os.symlink(os.path.dirname(JS), d + '/node_modules')
        if case == 'bad': open(f'{d}/src/{bad}', 'w').write(text)
        c = [re.sub(r'(?:^|(?<=shellcheck ))D(?=/|$)', D, a) for a in cmd]
        env = {**os.environ, 'PYTHONPATH': PY, 'PATH': f'{PY}/bin:{JS}:' + os.environ['PATH'], 'NO_COLOR': '1', 'CI': '1', 'PYTHONDONTWRITEBYTECODE': '1'}
        p = subprocess.run(c, cwd=d, env=env, capture_output=True, text=True, timeout=90, stdin=subprocess.DEVNULL)
        return p.returncode, (p.stdout + p.stderr).replace(d, '.')[:3000], ' '.join(c).replace(sys.executable, 'python3')
    except (OSError, subprocess.TimeoutExpired) as e: return None, f'{type(e).__name__}: {e}'[:300], ' '.join(cmd)
    finally: shutil.rmtree(d, ignore_errors=True)

def verdict(rc, out): return "NOT RUN" if rc is None else 'FAILS' if rc else 'PASSES, SAYS' if SAYS.search(out) else 'PASSES, SILENT'

if __name__ == '__main__':
    rows = []
    for t in T:
        if sys.argv[1:] and t[0] not in sys.argv[1:]: continue
        r = {c: run(t, c) for c in ('bad', 'empty', 'gone')}
        ok = bool(r['bad'][0])
        rows.append({'tool': t[0], 'judged': ok, **{c: {'exit': v[0], 'verdict': verdict(*v[:2]), 'command': v[2], 'output': v[1]} for c, v in r.items()}})
        print(f"{t[0]:18} bad file: exit {r['bad'][0]!s:5}" + (f" empty: {rows[-1]['empty']['verdict']:15} gone: {rows[-1]['gone']['verdict']}" if ok else ' NOT JUDGED'), flush=True)
    if not sys.argv[1:]: json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'result.json'), 'w'), indent=1)
