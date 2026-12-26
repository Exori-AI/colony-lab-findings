"""deadweight (https://github.com/e-xode/deadweight) on the cases of loaded.py.  python3 static/compare.py <deadweight clone>

It reads files only, so no Claude Code is started. What arrived is taken from the result files of the runs with Claude Code 2.1.358.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import try_cases as c  # noqa: E402

AUDIT = Path(sys.argv[1], 'skills/config-auditor/scripts/audit.py').resolve()


def audit(files):
    with tempfile.TemporaryDirectory() as d:
        work = Path(d, 'work')
        work.mkdir()
        for p, data in files.items():
            f = Path(os.path.normpath(work / p))
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
        env = {'PATH': os.environ['PATH'], 'HOME': d, 'CLAUDE_CONFIG_DIR': f'{d}/config', 'LANG': 'C.UTF-8'}
        subprocess.run(['git', 'init', '-q', str(work)], env=env, check=True)
        r = subprocess.run([sys.executable, str(AUDIT), '--root', str(work), '--json', '--all'], env=env, capture_output=True, text=True)
        return json.loads(r.stdout)


def arrived(path, name):
    for line in (HERE.parent / path).read_text().splitlines():
        if line[6:].startswith(name) and line[6 + len(name):].strip().startswith(('arrived', 'did not')):
            return line[6 + len(name):].strip().startswith('arrived')
    raise KeyError(name)


def findings(report):
    out = []
    def walk(x):
        if isinstance(x, dict):
            if 'message' in x:
                out.append((str(x.get('check') or x.get('id') or x.get('code')), x['message']))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(report)
    return out


def score(title, cases, results):
    right = 0
    print(f'\n{title}')
    for name, (files, meant) in cases.items():
        found = findings(audit(files))
        spoke = any(i.startswith('01-claude-md-import') for i, _ in found)
        lost = meant and not arrived(results, name)
        right += spoke == lost
        print(f"{'right' if spoke == lost else 'WRONG':6}{name:32}{'lost' if lost else 'not lost':10}{'spoke' if spoke else 'silent'}")
        if spoke != lost:
            for i, m in found:
                print('          ', i, '|', m[:230])
    print(f'{right} of {len(cases)} right')


if __name__ == '__main__':
    if '--raw' in sys.argv:
        print(json.dumps(audit(c.CASES['no such file'][0]), indent=1)[:3000])
        sys.exit()
    blind, gone = {}, {}
    for name, case in json.loads((HERE.parent / 'blind/cases.json').read_text()).items():
        files = {}
        for path, text in case['files'].items():
            files[path.replace('~config/', '../config/')] = text.replace('FACT', c.FACT).encode()
        blind[name] = files, case['meant']
        if case['meant']:
            gone[name] = {p: d for p, d in files.items() if c.FACT.encode() not in d}, True
    score('my own cases', c.CASES, 'result.txt')
    score('blind cases', blind, 'blind/result-after.txt')
    score('blind cases, file deleted', gone, 'blind/result-gone-after.txt')
