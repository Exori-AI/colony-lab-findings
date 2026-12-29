"""A PreToolUse hook whose script is missing: does the launcher decide whether the command runs?

    python3 launchers.py package/claude        (no model or account: a local server asks for one Bash command, then says "done")

Exit 0 if every row is as GUESS says. The guess is each launcher's own exit code: 2 blocks, any other lets the command run.
"""
import json
import subprocess
import sys

import try_cases

# command: (its exit code when the file is missing, does the Bash command run)
GUESS = {
    'python3 /no/such/hook.py': (2, False),
    'sh /no/such/hook.sh': (2, False),      # sh is dash here
    'perl /no/such/hook.pl': (2, False),
    'bash /no/such/hook.sh': (127, True),
    'node /no/such/hook.js': (1, True),
    '/no/such/hook.sh': (127, True),
}


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True).stdout.strip())
    wrong = 0
    for command, guess in GUESS.items():
        code = subprocess.run(['sh', '-c', command], capture_output=True).returncode
        hooks = {'PreToolUse': [{'matcher': 'Bash', 'hooks': [{'type': 'command', 'command': command}]}]}
        o = try_cases.run.start(program, try_cases.run.GO, settings=json.dumps({'hooks': hooks}).encode(), files=[('work/CLAUDE.md', b'hi\n')])
        got = (code, o['does'] == 'runs')
        wrong += got != guess
        print(f"{'right' if got == guess else 'WRONG':6}{command:26} exits {code:<4} command {'ran' if got[1] else 'did not run'}", flush=True)
    return 1 if wrong else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
