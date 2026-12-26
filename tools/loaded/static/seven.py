"""The lines I sent to agent-preflight, exactly as written there.  python3 static/seven.py <claude binary>

Each line alone in a CLAUDE.md, twice. "in" means the sentence of the file it points at was in what the model was sent.
The two "gone" lines are run with the file there: "in" shows that Claude Code does look for it, so without it something is lost.
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from marks import FACT, run

LINES = {
    '@/README.md': 'README.md', 'Style: **@gone.md**': 'gone.md', 'See @gone.md#hours': 'gone.md',
    '| Topic | File |\n|---|---|\n| Style | **@docs/style.md** |': 'docs/style.md',
    'For database changes: @docs/guide.md#migrations': 'docs/guide.md',
}


def one(program, line):
    files = [('work/CLAUDE.md', (line + '\n').encode()), ('work/' + LINES[line], FACT.format(1).encode() + b'\n')]
    return 'in' if FACT.format(1) in run.start(program, run.GO, files=files)['sent'] else 'out'


if __name__ == '__main__':
    print(subprocess.run([sys.argv[1], '--version'], capture_output=True, text=True).stdout.strip())
    with ThreadPoolExecutor(4) as pool:
        got = list(pool.map(lambda l: one(sys.argv[1], l), [l for l in LINES for _ in range(2)]))
    for i, line in enumerate(LINES):
        print(f"{line.splitlines()[-1]:50}{got[2 * i]} {got[2 * i + 1]}")
