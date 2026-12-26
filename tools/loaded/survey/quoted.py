"""How many public CLAUDE.md files load a file they only name in backticks?

    python3 survey/quoted.py collect <folder>              # the same choice of files as survey.py
    python3 survey/quoted.py run <folder> <claude binary>
    python3 survey/quoted.py count <folder>

Counts files of the repo that stand behind an @ in the CLAUDE.md, but only in backticks, a code block or a comment. Such a file should stay out.
Each is replaced by one sentence, and a local server that plays the model says which sentences came. Prints no names of repos.
"""
import base64
import json
import sys
from pathlib import Path

import survey


def every_at(text):
    """survey.py looks for an @ only outside code. Here all of the text counts."""
    return text


def count(folder):
    files = [json.loads(l) for l in open(folder / 'files.jsonl')]
    read = [o for o in files if 'failed' not in o and not o.get('cut')]
    runs = [json.loads(l) for l in open(folder / 'runs.jsonl')]
    ran = [o for o in runs if 'came' in o]
    print(f'{len(files)} files picked, {len(read)} read')
    print(f'{len(runs)} have an @, {len(ran)} of those ran, {sum(bool(o["came"]) for o in ran)} name a file of the repo behind an @')
    quoted = []
    for o in ran:
        text = base64.b64decode(o['raw']).decode('utf-8', 'replace')
        plain = survey.targets(SURVEY_OUTSIDE(text), set(o['came']))
        quoted += [(o['repo'], p, came) for p, came in o['came'].items() if p not in plain]
    came = [q for q in quoted if q[2]]
    print(f'only in code or a comment: {len(quoted)} files named in {len({r for r, _, _ in quoted})} CLAUDE.md')
    print(f'loaded all the same: {len(came)} files in {len({r for r, _, _ in came})} CLAUDE.md')


SURVEY_OUTSIDE = survey.outside_code

if __name__ == '__main__':
    what, folder = sys.argv[1], Path(sys.argv[2])
    if what == 'collect':
        survey.outside_code = every_at
        survey.collect(folder)
    elif what == 'run':
        survey.run(folder, sys.argv[3])
    else:
        count(folder)
