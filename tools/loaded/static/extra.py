"""Does the hook name a file that came in although it was only named in backticks?  python3 static/extra.py <claude binary>

The lines of spans.py. A row is right if the hook speaks exactly when a file in backticks arrived.
"""
import subprocess
import sys

import lines
import spans
import try_cases

LINES = spans.lines.LINES + ['- Never `git add @a.md --force`\n\n@a.md', '- Never `git add @gone.md --force`', '- Use `x @a.md y` or `x @b.md y`', '- `x @a.md#part y`']


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True).stdout.strip(), flush=True)
    right = 0
    for line in LINES:
        meant = line == 'Read @a.md now' or line.endswith('\n@a.md')
        files = {'CLAUDE.md': line.encode() + b'\n', **{n: lines.FACT.format(n).encode() + b'\n' for n in lines.NAMES if n != 'gone.md'}}
        sent, said = try_cases.go(program, files)
        came = {n for n in lines.NAMES if '@' + n in line and lines.FACT.format(n) in sent}
        named = {n for n in lines.NAMES if f'only names @{n}' in said}
        ok = named == (set() if meant else came)
        right += ok
        print(f"{'right' if ok else 'WRONG':6}{line.replace(chr(10), '⏎'):42}in: {' '.join(sorted(came)) or '-':12}named: {' '.join(sorted(named)) or '-'}", flush=True)
    print(f'{right} of {len(LINES)} right')
    return 0 if right == len(LINES) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
