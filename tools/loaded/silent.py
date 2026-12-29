"""The hook says nothing while all is well. Can you tell that from a hook that never ran?

    python3 silent.py package/claude [another loaded.py]

An older session without a problem is already on record. Each case runs twice, a local server in place of the model, and asks right after:
what does --last say, and what does --session say for the id the run was given? Exit 0 if every row is as it should be.
"""
import json
import shutil
import sys
import tempfile
import uuid
from pathlib import Path

import try_cases

WELL = {'CLAUDE.md': 'Read @a.md\n', 'a.md': 'hi there\n'}
LOST = {'CLAUDE.md': 'Read @gone.md\n'}
OLD = ('config/loaded/old.jsonl', b'{"file": "/etc/hostname", "why": "session_start"}\n')
# name: (files, how the hook is set up, extra environment, --session should exit, lines the hook should say)
CASES = {
    'all well': (WELL, 'ok', '', 0, 0),
    'an import lost': (LOST, 'ok', '', 20, 1),
    'no hook, import lost': (LOST, 'none', '', 22, 0),
    'wrong path, import lost': (LOST, 'wrong', '', 22, 0),
    'no CLAUDE.md': ({}, 'ok', '', 0, 0),
    'LOADED_OK, all well': (WELL, 'ok', 'LOADED_OK=1 ', 0, 1),
    'LOADED_OK, import lost': (LOST, 'ok', 'LOADED_OK=1 ', 20, 1),
    'LOADED_OK, wrong path': (LOST, 'wrong', 'LOADED_OK=1 ', 22, 0),
}


def main(program, loaded=try_cases.HERE / 'loaded.py'):
    wrong = 0
    for name, (files, setup, env, want, lines) in CASES.items():
        for _ in range(2):
            with tempfile.TemporaryDirectory() as d:
                shutil.copy(loaded, f'{d}/loaded.py')
                sid = str(uuid.uuid4())
                hook = f"{env}python3 {d}/{'loaded.py' if setup == 'ok' else 'elsewhere.py'} || exit 1"
                ask = '; '.join(f'python3 {d}/loaded.py {a} > {d}/{f}; echo $? >> {d}/{f}' for a, f in (('--last', 'last'), (f'--session {sid}', 'session')))
                hooks = {} if setup == 'none' else {e: [{'hooks': [{'type': 'command', 'command': hook}]}] for e in try_cases.EVENTS}
                hooks['SessionEnd'] = [{'hooks': [{'type': 'command', 'command': ask}]}]
                o = try_cases.run.start(program, try_cases.run.GO + ['--session-id', sid, '--output-format', 'stream-json', '--verbose'],
                                        settings=json.dumps({'hooks': hooks}).encode(), files=[OLD] + [(f'work/{p}', t.encode()) for p, t in files.items()])
                last, session = (Path(d, f).read_text().split()[-1] for f in ('last', 'session'))
            said = sum('nstruction files' in l and 'systemMessage' not in l for l in o['out'])
            ok = session == str(want) and said == lines
            wrong += not ok
            print(f"{'right' if ok else 'WRONG':6}{name:26}--last {last:4}--session {session:4}hook said {said}", flush=True)
    return 1 if wrong else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
