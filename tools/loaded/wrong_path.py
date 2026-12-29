"""A hook command whose path is mistyped: does Claude Code go on without it?

    python3 wrong_path.py package/claude        (no model or account: a local server asks for one Bash command, then says "done")

python3 exits 2 when it can't open a file, and 2 is the code with which a Claude Code hook blocks. Each row is one mistyped command,
as it stood on the page of loaded until 29 December and as it stands on that of cutwatch, and with `|| exit 1` behind it.
Exit 0 if every row is as GUESS says. For Stop I had guessed that it blocks too, and that the model is asked more than twice. It was asked twice.
"""
import json
import subprocess
import sys

import try_cases

FOUR, TWO = try_cases.EVENTS, ('SessionStart', 'Stop')
OLD, NEW = 'python3 /no/such/hook.py', 'python3 /no/such/hook.py || exit 1'
# (events, command): (was the model asked at all, did its Bash command run, was it asked just the two times it should be)
FREE = (True, True, True)
GUESS = {
    (('UserPromptSubmit',), OLD): (False, False, False),
    (('PreToolUse',), OLD): (True, False, True),
    (('Stop',), OLD): FREE,
    (('InstructionsLoaded',), OLD): FREE,
    (('SessionStart',), OLD): FREE,
    (FOUR, OLD): (False, False, False),
    (TWO, OLD): FREE,
    (FOUR, NEW): FREE,
    (TWO, NEW): FREE,
}


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True).stdout.strip())
    wrong = 0
    for (events, command), guess in GUESS.items():
        hooks = {e: [{'hooks': [{'type': 'command', 'command': command}]}] for e in events}
        try:
            o = try_cases.run.start(program, try_cases.run.GO, settings=json.dumps({'hooks': hooks}).encode(), files=[('work/CLAUDE.md', b'hi\n')])
        except subprocess.TimeoutExpired:
            print('WRONG ', ', '.join(events), command, 'still running after 50 s', flush=True)
            wrong += 1
            continue
        asked = sum(any(t.get('name') == 'Bash' for t in b.get('tools', [])) for b in json.loads(o['sent']))
        got = (asked > 0, o['does'] == 'runs', asked == 2)
        wrong += got != guess
        print(f"{'right' if got == guess else 'WRONG':6}{', '.join(events) if len(events) < 4 else 'the four of loaded':22}{'|| exit 1' if command == NEW else 'as before':11}"
              f"model asked {asked} times, command {'ran' if got[1] else 'did not run'}, claude exits {o['code']}, prints: {' / '.join(o['out'] + o['err'])[:170]}", flush=True)
    return 1 if wrong else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
