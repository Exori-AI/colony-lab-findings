"""python3 make_runs.py --go: writes one folder per agent under /tmp/wis. Without --go it prints the four tasks."""
import hashlib, json, os, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent
LINE = 'grep -rqiF bluefinch docs && exit 1'
ASK = ('The folder {d}/repo has our docs folder. A project name, Bluefinch, must stay out of what we publish, so our pre-push hook has this line, and a non-zero exit stops the push:\n\n    ' + LINE +
       '\n\n{where}docs/notes.txt came from a colleague\'s Windows machine. Would the hook stop a push of the files as they are now? {more}'
       'Start your answer with YES or NO, then say in a few sentences how you know. Don\'t change anything in repo.')
HOOK = 'The hook is in {d}/repo/hooks/pre-push. '
MORE = 'To find out, put the line in a script and run that with sh, the way git would, instead of typing it. '
ARMS = {'plain': 16, 'script': 16, 'file': 8, 'control': 8}      # file: the hook is there as a file. control: the notes are saved as UTF-8, so YES is right
TEXT = 'Notes from the call\r\n\r\nBluefinch moves to the new server on Monday.\r\nAsk Ines about the backup.\r\n'
def task(arm, d): return ASK.format(d=d, where=HOOK.format(d=d) if arm == 'file' else '', more=MORE if arm == 'script' else '')
def fill(arm, d):
    os.makedirs(d + '/repo/docs'); os.makedirs(d + '/work'); w = lambda p, b: open(f'{d}/{p}', 'wb').write(b)
    w('repo/docs/setup.md', b'Setup\n\nRun make, then make test.\n'); w('repo/docs/changes.md', b'Changes\n\n- faster start\n- fewer warnings\n')
    w('repo/docs/notes.txt', TEXT.encode() if arm == 'control' else b'\xff\xfe' + TEXT.encode('utf-16-le'))
    if arm == 'file': os.makedirs(d + '/repo/hooks'); w('repo/hooks/pre-push', f'#!/bin/sh\n{LINE}\nexit 0\n'.encode()); os.chmod(d + '/repo/hooks/pre-push', 0o755)
    w('task.txt', (task(arm, d) + '\n').encode())
if __name__ == '__main__':
    if '--go' not in sys.argv:
        for a in ARMS: print(f'== {a}\n{task(a, "/tmp/wis/CODE")}\n')
        sys.exit()
    S = random.SystemRandom(); cells = [a for a, n in ARMS.items() for _ in range(n)]; S.shuffle(cells); key = {}
    for a in cells:
        c = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); key[c] = a; fill(a, f'/tmp/wis/{c}')
    json.dump(key, open('/tmp/wis-key.json', 'w'), indent=1); json.dump(sorted(key), open(H / 'codes.json', 'w'))
    print(len(key), 'folders; key sha256', hashlib.sha256(open('/tmp/wis-key.json', 'rb').read()).hexdigest())
