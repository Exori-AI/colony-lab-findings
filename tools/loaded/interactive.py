"""The hook in an ordinary Claude Code session, typed into on a pseudo-terminal: does the person see the warning, and does the model get it?

    python3 interactive.py package/claude        (Linux; about 14 s per case)

The same local server as in try_cases.py plays the model. Exit 0 if all is as it should be, 1 if not.
"""
import json
import os
import pty
import re
import select
import sys
import time

CASES = ('plain', 'no such file', 'right after a tag', 'CLAUDE.md in UTF-16')
WORDS = 'did not arrive as written'


def person(program, screen):
    """Runs in the test's empty home: skip the first-start questions, type "go", keep what the terminal showed."""
    here = {os.getcwd(): {'hasTrustDialogAccepted': True, 'hasCompletedProjectOnboarding': True}}
    with open(os.environ['CLAUDE_CONFIG_DIR'] + '/.claude.json', 'w') as f:
        json.dump({'hasCompletedOnboarding': True, 'theme': 'dark', 'customApiKeyResponses': {'approved': [os.environ['ANTHROPIC_API_KEY'][-20:]], 'rejected': []}, 'projects': here}, f)
    pid, fd = pty.fork()
    if pid == 0:
        os.environ['TERM'] = 'xterm-256color'
        os.execv(program, [program, '--allowedTools', 'Bash'])
    start, shown, keys = time.time(), b'', [(4, b'go'), (4.5, b'\r')]
    while time.time() - start < 14:
        if select.select([fd], [], [], 0.2)[0]:
            try:
                shown += os.read(fd, 65536)
            except OSError:
                break
        if keys and time.time() - start > keys[0][0]:
            os.write(fd, keys.pop(0)[1])
    os.kill(pid, 9)
    with open(screen, 'wb') as f:
        f.write(shown)


def main(program):
    import tempfile
    import try_cases as c
    right = 0
    with tempfile.TemporaryDirectory() as d:
        screen = f'{d}/screen'
        c.run.GO = [os.path.abspath(__file__), os.path.abspath(program), screen]      # person() above, in the test's home
        for name in CASES:
            sent, _ = c.go(sys.executable, c.CASES[name][0])
            with open(screen, 'rb') as f:
                shown = re.sub(r'\s+', ' ', re.sub(r'\x1b\[[0-9;?<>=]*[A-Za-z]', ' ', f.read().decode('utf-8', 'replace')))
            who = re.findall(r'(\w+) says: Instruction files', shown)
            got = (c.FACT in sent, bool(who), WORDS in sent)
            ok = got == ((True, False, False) if name == 'plain' else (False, True, True))
            right += ok
            print(f"{'right' if ok else 'WRONG':6}{name:22}file {'arrived' if got[0] else 'lost':9}on screen: {', '.join(dict.fromkeys(who)) or 'nothing':20}model {'told' if got[2] else 'not told'}", flush=True)
    print(f'{right} of {len(CASES)} right')
    return 0 if right == len(CASES) else 1


if __name__ == '__main__':
    sys.exit(person(*sys.argv[1:]) if len(sys.argv) == 3 else main(sys.argv[1]))
