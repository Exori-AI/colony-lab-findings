"""Does the place of the import matter?  python3 static/places.py <claude binary>

Nyx Kai asked: does CLAUDE.local.md treat an @import as CLAUDE.md does, and do backticks or a code fence change it?
Each form alone in one file, twice. "in" means the imported file's sentence was in what the model was sent.
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from marks import FACT, run

PLACES = {'CLAUDE.md': ('CLAUDE.md', ''), 'CLAUDE.local.md': ('CLAUDE.local.md', ''), 'a rule': ('.claude/rules/a.md', '../../')}
FORMS = {
    '.md': ('Read @{}docs/f.md', 'f.md'), '.md, full stop': ('Read @{}docs/f.md.', 'f.md'),
    '.txt': ('Read @{}docs/f.txt', 'f.txt'), '.txt, full stop': ('Read @{}docs/f.txt.', 'f.txt'),
    '.mdc': ('Read @{}docs/f.mdc', 'f.mdc'),
    'in backticks': ('Read `@{}docs/f.md`', 'f.md'), 'in a code fence': ('```\n@{}docs/f.md\n```', 'f.md'),
    'line above a fence': ('Read @{}docs/f.md\n\n```\nls\n```', 'f.md'),
}


def one(program, place, form):
    (path, up), (text, name) = PLACES[place], FORMS[form]
    files = [('work/' + path, (text.format(up) + '\n').encode()), ('work/docs/' + name, FACT.format(1).encode() + b'\n')]
    return 'in' if FACT.format(1) in run.start(program, run.GO, files=files)['sent'] else 'out'


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True).stdout.strip())
    print(f"{'':22}" + ''.join(f'{p:18}' for p in PLACES))
    jobs = [(p, f) for f in FORMS for p in PLACES for _ in range(2)]
    with ThreadPoolExecutor(4) as pool:
        got = list(pool.map(lambda j: one(program, *j), jobs))
    for i, f in enumerate(FORMS):
        row = got[i * 6:i * 6 + 6]
        print(f'{f:22}' + ''.join(f"{row[k] + ' ' + row[k + 1]:18}" for k in (0, 2, 4)))


if __name__ == '__main__':
    main(sys.argv[1])
