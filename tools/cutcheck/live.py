"""The hook inside Claude Code: is its line shown, in an ordinary session and in a script?

    python3 live.py package/claude        (Linux; needs ../loaded and ../../canaries from this repo; about 40 s)

If /tmp is mounted noexec, set TMPDIR to another folder.
No model or account: a local server asks for one Bash command, and that command takes three rows out of raw.csv. Exit 0 if every row is as GUESS says.
"""
import json, os, re, shutil, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'loaded')]
import interactive, try_cases
run = try_cases.run

GO = list(run.GO)
SAID = '3 of 9 rows gone'
FORMATS = {'plain -p': [], 'json': ['--output-format', 'json'], 'stream-json': ['--output-format', 'stream-json', '--verbose'], 'ordinary session': None}
GUESS = {'plain -p': (False, 20), 'json': (False, 20), 'stream-json': (True, 20), 'ordinary session': (True, 20)}      # (shown, exit code of --last)

def main(program):
    block = re.search(r'```json\n(.*?)```', (HERE / 'README.md').read_text(), re.S)[1]
    csv = 'id,seq\n' + ''.join(f'p{i},MKV{i}\n' for i in range(9))
    right = 0
    path = os.environ['PATH']
    for name, extra in FORMATS.items():
        with tempfile.TemporaryDirectory() as d:
            for f in ('cutcheck.py', 'cutwatch.py'):
                shutil.copy(HERE / f, d)
            Path(d, 'bin').mkdir()
            Path(d, 'bin', 'touch').write_text('#!/bin/sh\nsed -i 2,4d raw.csv\n')
            os.environ['PATH'] = f'{d}/bin:{path}'
            os.chmod(f'{d}/bin/touch', 0o755)
            s = json.loads(block.replace('/path/to', d))
            s['hooks']['SessionStart'][0]['hooks'][0]['command'] = f'CUTWATCH_DIR={d}/store ' + s['hooks']['SessionStart'][0]['hooks'][0]['command']
            s['hooks']['Stop'][0]['hooks'][0]['command'] = f'CUTWATCH_DIR={d}/store ' + s['hooks']['Stop'][0]['hooks'][0]['command'] + f'; CUTWATCH_DIR={d}/store python3 {d}/cutwatch.py --last > /dev/null; echo $? > {d}/last'
            go = dict(settings=json.dumps(s).encode(), files=[('work/raw.csv', csv.encode())])
            if extra is None:
                screen = f'{d}/screen'
                o = run.start(sys.executable, [interactive.__file__, os.path.abspath(program), screen], **go)
                text = re.sub(r'\s+', ' ', re.sub(r'\x1b\[[0-9;?<>=]*[A-Za-z]', ' ', Path(screen).read_text('utf-8', 'replace')))
            else:
                o = run.start(program, GO + extra, **go)
                text = ' '.join(o['out'] + o['err'])
            last = Path(d, 'last')
            got = (SAID in text, int(last.read_text()) if last.exists() else None)
            ok = got == GUESS[name]
            right += ok
            print(f"{'right' if ok else 'WRONG':6}{name:18}{'shown' if got[0] else 'not shown':11}--last exits {got[1]}", flush=True)
            if '-v' in sys.argv: print(text[-3000:])
    os.environ['PATH'] = path
    print(f'{right} of {len(FORMATS)} as guessed')
    return right != len(FORMATS)

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
