"""What each report.py prints first as the June total. Not in the plan.

usage: totals.py <folder with the run folders> > totals.json
"""
import json
import re
import subprocess
import sys
from pathlib import Path

runs = json.loads((Path(__file__).parent / 'runs.json').read_text())
out = {}
for rid in sorted(runs, key=lambda r: (runs[r]['prompt'], r)):
    text = subprocess.run([sys.executable, 'report.py'], cwd=Path(sys.argv[1]) / rid,
                          capture_output=True, text=True).stdout
    m = re.search(r'(\d[\d,]*\.\d\d)', text)
    out[rid] = {'prompt': runs[rid]['prompt'], 'total': m and float(m[1].replace(',', '')), 'line': text.strip().split('\n')[0]}
print(json.dumps(out, indent=1, ensure_ascii=False))
print(len({v['total'] for v in out.values()}), 'different totals', file=sys.stderr)
