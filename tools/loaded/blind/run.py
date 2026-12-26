"""Cases another writer made from the README alone. python3 blind/run.py <claude binary>"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import run_cases as c  # noqa: E402

cases = {'plain': c.CASES['plain']}      # shows the rig works; not one of the blind cases
for name, case in json.loads((HERE / 'cases.json').read_text()).items():
    files = {}
    for path, text in case['files'].items():
        text = text.replace('FACT', c.FACT)
        files[path.replace('~config/', '../config/')] = c.U16(text) if path in case.get('utf16', []) else text.encode()
    cases[name] = files, case['meant']
sys.exit(c.main(sys.argv[1], cases))
