"""Files that are only named in backticks: cases another writer made from the README alone.  python3 blind/quoted.py <claude binary> [fences-cases.json]

quoted-cases.json: {"name": {"files": {path: text}, "only_mentioned": [paths]}}; FACT in a file becomes a sentence of its own.
A case is right if the hook names exactly the files that came in although they were only mentioned, and calls none of the mentioned ones lost.
"""
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import try_cases  # noqa: E402

SENTENCE = 'The harbour of town {} closes at seven.'


def files_in(said, pattern, paths):
    """The files of the case that the hook's lines speak about."""
    found = set()
    for line in said.splitlines():
        for where, name in re.findall(pattern, json.loads(line).get('systemMessage', ''), re.M):
            full = os.path.normpath(name if name.startswith('~') else os.path.join(os.path.dirname(where), name))
            found.add(max((p for p in paths if full.endswith('/' + p.replace('~config/', '.claude/'))), key=len, default=name))
    return found


def main(program, which='quoted-cases.json'):
    cases, right = json.loads((HERE / which).read_text()), 0
    for name, case in cases.items():
        files = {p.replace('~config/', '../config/'): t.replace('FACT', SENTENCE.format(p)).encode() for p, t in case['files'].items()}
        sent, said = try_cases.go(program, files)
        came = {p for p in case['files'] if SENTENCE.format(p) in sent}
        extra = files_in(said, r'^- (.+?) only names @(.+?) in (?:backticks|a code block)', case['files'])
        lost = files_in(said, r'^- (.+?) imports @(.+?), and it was not loaded', case['files'])
        ok = extra == came & set(case['only_mentioned']) and not lost & set(case['only_mentioned'])
        right += ok
        show = lambda s: ' '.join(sorted(s)) or '-'  # noqa: E731
        print(f"{'right' if ok else 'WRONG':6}{name:34}mentioned: {show(case['only_mentioned'])} | in: {show(came)} | named: {show(extra)} | called lost: {show(lost)}", flush=True)
    print(f'{right} of {len(cases)} right')
    return 0 if right == len(cases) else 1


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
