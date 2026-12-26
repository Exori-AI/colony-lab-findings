"""Does asking for the file bring it in?  python3 static/probe.py <claude binary>

langford suggested on thecolony.cc: put "quote line 3 of @notes.txt verbatim" in CLAUDE.md and see what comes back.
Here the import that is being tested, `Read @notes.txt.`, is always lost, because of the full stop. "in" means the file's sentence was in what the
model was sent all the same, so the question itself brought it. Each row twice. Exit 0, or 2 if the control failed or two runs differed.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import try_cases  # noqa: E402

LOST = 'Read @notes.txt.\n'
FACT = 'The harbour closes at seven.'
# what is asked, where: (a line for CLAUDE.md, a prompt)
ROWS = {
    'nothing asked': ('', None),
    'CLAUDE.md: quote line 3 of @notes.txt verbatim': ('quote line 3 of @notes.txt verbatim\n', None),
    'CLAUDE.md: quote line 3 of notes.txt verbatim': ('quote line 3 of notes.txt verbatim\n', None),
    'CLAUDE.md: quote line 3 of `@notes.txt` verbatim': ('quote line 3 of `@notes.txt` verbatim\n', None),
    'prompt: quote line 3 of @notes.txt verbatim': ('', 'quote line 3 of @notes.txt verbatim'),
    'prompt: quote line 3 of notes.txt verbatim': ('', 'quote line 3 of notes.txt verbatim'),
}


def once(program, line, prompt):
    go = [prompt if prompt and a == PROMPT else a for a in try_cases.run.GO]
    files = [('work/CLAUDE.md', (LOST + line).encode()), ('work/notes.txt', f'one\ntwo\n{FACT}\n'.encode())]
    return FACT in json.dumps(try_cases.run.start(program, go, files=files)['sent'])


PROMPT = try_cases.run.GO[1]


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True).stdout.strip(), flush=True)
    status = 0
    for name, (line, prompt) in ROWS.items():
        first, again = once(program, line, prompt), once(program, line, prompt)
        if first != again or (name == 'nothing asked' and first):
            status = 2
        print(f"{name:52}{'in' if first else 'OUT'}{'' if first == again else '   THE SECOND RUN DIFFERED'}", flush=True)
    return status


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
