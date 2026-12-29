"""The hook inside Claude Code: is its line shown, in an ordinary session and in a script?

    python3 live.py package/claude        (Linux; needs ../loaded and ../../canaries from this repo; about 40 s)
    python3 live.py package/claude --between      the line about what went between two sessions, for a file without an id

If /tmp is mounted noexec, set TMPDIR to another folder.
No model or account: a local server asks for one Bash command, and that command takes three rows out of raw.csv. Exit 0 if every row is as GUESS says.
The ordinary session is typed into at fixed times. On a busy machine that comes too early: "--last exits None" means the session never got to its end, so run it again (1 of 4 runs on 29 December, beside a big test).
With --between, the hook command first plays a whole earlier session by hand (start and end) and then changes one cell; the session in Claude Code is the second one.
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
BETWEEN = '1 of the old ones gone or changed (no id to go by, first: row 7)'
GUESS_BETWEEN = {'plain -p': False, 'json': False, 'stream-json': True, 'ordinary session': True}      # shown

def between(program):
    block = re.search(r'```json\n(.*?)```', (HERE / 'README.md').read_text(), re.S)[1]
    csv = 'colour,size\n' + ''.join(f'c{i % 4},{i * i}\n' for i in range(1, 21))
    right = 0
    for name, extra in FORMATS.items():
        with tempfile.TemporaryDirectory() as d:
            for f in ('cutcheck.py', 'cutwatch.py'):
                shutil.copy(HERE / f, d)
            Path(d, 'hook.sh').write_text(f"""export CUTWATCH_DIR={d}/store
now=$(cat)
for e in SessionStart Stop; do echo '{{"session_id":"earlier","cwd":"'"$PWD"'","hook_event_name":"'$e'"}}' | python3 {d}/cutwatch.py > /dev/null; done
sed -i 8s/49/50/ raw.csv
echo "$now" | python3 {d}/cutwatch.py
""")
            s = json.loads(block.replace('/path/to', d))
            s['hooks']['SessionStart'][0]['hooks'][0]['command'] = f'sh {d}/hook.sh'
            s['hooks']['Stop'][0]['hooks'][0]['command'] = f'CUTWATCH_DIR={d}/store ' + s['hooks']['Stop'][0]['hooks'][0]['command']
            text, _ = session(program, d, extra, settings=json.dumps(s).encode(), files=[('work/raw.csv', csv.encode())])
            got = BETWEEN in text
            ok = got == GUESS_BETWEEN[name]
            right += ok
            print(f"{'right' if ok else 'WRONG':6}{name:18}{'shown' if got else 'not shown'}", flush=True)
            if '-v' in sys.argv: print(text[-3000:])
    print(f'{right} of {len(FORMATS)} as guessed')
    return right != len(FORMATS)

def session(program, d, extra, **go):
    if extra is None:
        screen = f'{d}/screen'
        o = run.start(sys.executable, [interactive.__file__, os.path.abspath(program), screen], **go)
        return re.sub(r'\s+', ' ', re.sub(r'\x1b\[[0-9;?<>=]*[A-Za-z]', ' ', Path(screen).read_text('utf-8', 'replace'))), o
    o = run.start(program, GO + extra, **go)
    return ' '.join(o['out'] + o['err']), o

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
            text, _ = session(program, d, extra, **go)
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
    sys.exit((between if '--between' in sys.argv else main)(sys.argv[1]))
