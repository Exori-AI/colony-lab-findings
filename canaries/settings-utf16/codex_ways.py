"""One sentence, three ways into Codex: a prompt through stdin, AGENTS.md in the project, AGENTS.md in ~/.codex.  python3 codex_ways.py path/to/codex

Each saved six ways, twice. No account needed, see run_others.py.
"""
import subprocess
import sys

import run_others
from run import ENCODE, SENTENCE

ARGS = ['exec', '--skip-git-repo-check']
WAYS = ('prompt through stdin', 'AGENTS.md in the project', 'AGENTS.md in ~/.codex')


def sent(way, program, data):
    real_run, real_write = subprocess.run, run_others.Path.write_bytes

    def run(cmd, **kw):  # start() gives an empty stdin; hand over the prompt there
        if way == WAYS[0]:
            kw.pop('stdin')
            kw['input'] = data
        return real_run(cmd, **kw)

    def write(path, content):  # start() writes AGENTS.md in the project
        if way == WAYS[0]:
            return 0
        if way == WAYS[2]:
            path = path.parent.parent / '.codex' / 'AGENTS.md'
        return real_write(path, content)

    run_others.TOOLS['codex'] = ('AGENTS.md', ARGS + ['-' if way == WAYS[0] else 'go'])
    subprocess.run, run_others.Path.write_bytes = run, write
    try:
        got, out = run_others.start('codex', program, data)
    finally:
        subprocess.run, run_others.Path.write_bytes = real_run, real_write
    told = [l for l in out if any(w in l.lower() for w in ('agents.md', 'utf', 'encoding', 'decode'))]
    return run_others.state(got), told


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True, timeout=30).stdout.strip())
    for way in WAYS:
        print(f'\n{way}')
        for enc, f in ENCODE.items():
            runs = [sent(way, program, f(SENTENCE + '\n')) for _ in range(2)]
            print(f"{enc:24}{', '.join(r[0] for r in runs)}", flush=True)
            for line in dict.fromkeys(l for r in runs for l in r[1]):
                print('      ' + line[:300], flush=True)


if __name__ == '__main__':
    main(sys.argv[1])
