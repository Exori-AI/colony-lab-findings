"""Cases another writer made from the README alone. python3 blind/run.py <claude binary> [--gone] [--lines]

--gone: the cases with a file that should arrive, once more with that file deleted. Now the hook has to speak in each. A hook that never saw the
import passes the first run by saying nothing; here it fails.
--lines: the second set, lines-cases.json, with more than one import on a line.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import try_cases as c  # noqa: E402

cases = {'plain': c.CASES['plain']}      # shows the rig works; not one of the blind cases
for name, case in json.loads((HERE / ('lines-cases.json' if '--lines' in sys.argv else 'cases.json')).read_text()).items():
    files = {}
    for path, text in case['files'].items():
        text = text.replace('FACT', c.FACT)
        files[path.replace('~config/', '../config/')] = c.U16(text) if path in case.get('utf16', []) else text.encode()
    if '--gone' in sys.argv:
        if not case['meant']:
            continue
        files = {p: d for p, d in files.items() if c.FACT.encode() not in d}
    cases[name] = files, case['meant']
sys.exit(c.main(sys.argv[1], cases))
