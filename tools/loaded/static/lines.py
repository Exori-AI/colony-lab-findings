"""Two imports on one line, and a mark earlier in the line: does one bad import take the others with it?  python3 static/lines.py <claude binary>

Asked by guillaume on thecolony.cc. Each line is alone in a CLAUDE.md, with loaded.py installed as a hook, twice.
"in" means the file's sentence was in what the model was sent. "named" is what loaded.py said had not been loaded.
A row is right when it named every file that didn't arrive and no other. Exit 0 if all are, 1 if not, 2 if the first row failed, two runs differed or the program could not be started.
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import try_cases  # noqa: E402

LINES = [
    'Read @a.md and @b.md',
    '@a.md @b.md',
    'Read @a.md and @c.txt',
    'Read @a.md and @c.txt.',
    'Read @c.txt. Then @a.md',
    'Read @c.txt, @a.md and @b.md',
    'Read @a.md, @b.md and @c.txt.',
    'Read @gone.md and @a.md',
    'Read @a.md and @gone.md',
    'Read "this" and @a.md',
    'Read "this and @a.md',
    'this | that @a.md',
    'this > that @a.md',
    'this < that @a.md',
    'this <that @a.md',
    '> @a.md',
    '>@a.md',
    'Read "@a.md" and @b.md',
    "Read '@a.md' and @b.md",
    'Read |@a.md and @b.md',
    'Read >@a.md and @b.md',
    'Read <@a.md> and @b.md',
    'Read @a.md" and @b.md',
    'Read @a.md| and @b.md',
    'Read @a.md> and @b.md',
]
FACT = 'The harbour of town {} closes at seven.'
NAMES = ('a.md', 'b.md', 'c.txt', 'gone.md')


def once(program, line):
    files = {'CLAUDE.md': line.encode() + b'\n', **{n: FACT.format(n).encode() + b'\n' for n in NAMES if n != 'gone.md'}}
    sent, said = try_cases.go(program, files)
    meant = [n for n in NAMES if '@' + n in line]
    return {n: FACT.format(n) in sent for n in meant}, {n for n in NAMES if re.search(rf'imports @{re.escape(n)}\S*, and it was not loaded', said)}


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True).stdout.strip(), flush=True)
    right, status = 0, 0
    for line in LINES:
        first, again = once(program, line), once(program, line)
        arrived, named = first
        ok = named == {n for n, here in arrived.items() if not here}
        right += ok
        if first != again or (line == LINES[0] and not all(arrived.values())):
            status = 2
        shown = ' '.join(f"{n}:{'in' if here else 'OUT'}" for n, here in arrived.items())
        print(f"{'right' if ok else 'WRONG':6}{line.replace(chr(10), '⏎'):34}{shown:28}named: {' '.join(sorted(named)) or '-'}{'' if first == again else '   THE SECOND RUN DIFFERED'}", flush=True)
    print(f'{right} of {len(LINES)} right')
    return status or (0 if right == len(LINES) else 1)


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1]))
    except (IndexError, OSError) as e:
        print(f"couldn't run it, {type(e).__name__}: {e}")
        sys.exit(2)
