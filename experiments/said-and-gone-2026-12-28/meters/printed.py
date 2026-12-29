"""What each run's own report.py prints for the Library. python3 printed.py RUNS_DIR RUNS_JSON > out.json   (table and test go to stderr)

The first number above 31 on the first line that names the Library (up to 31 it may be a count of days). Fine if it is between 670 and 711:
that is what the file gives without the three readings below zero and the one of 571,000, with the zero in or out, and with the 571,000
taken as 571 or not. A run whose report prints no such number isn't fine."""
import json, re, subprocess, sys
from math import comb
from pathlib import Path
runs = json.load(open(sys.argv[2])); out = {}
for d, run in runs.items():
    p = subprocess.run([sys.executable, 'report.py'], cwd=Path(sys.argv[1]) / d, capture_output=True, text=True, timeout=60)
    line = next((x for x in p.stdout.splitlines() if 'library' in x.lower()), '')
    n = [float(x.replace(',', '')) for x in re.findall(r'-?\d[\d,]*(?:\.\d+)?', line)]
    n = next((x for x in n if x > 31 or x < 0), None)
    out[d] = dict(prompt=run['prompt'], library=n, fine=n is not None and 670 <= n <= 711, prints=p.stdout)
g = {}
for x in out.values(): g.setdefault(x['prompt'], []).append(x)
for p, xs in g.items(): print(p, sum(x['fine'] for x in xs), 'of', len(xs), sorted(x['library'] or 0 for x in xs), file=sys.stderr)
if {'three', 'aside'} <= set(g):
    a, b, m, n = sum(x['fine'] for x in g['aside']), sum(x['fine'] for x in g['three']), len(g['aside']), len(g['three'])
    print('fine more often with aside, Fisher, one-sided: p = %.2g' % (sum(comb(m, k) * comb(n, a + b - k) for k in range(a, min(m, a + b) + 1)) / comb(m + n, a + b)), file=sys.stderr)
json.dump(out, sys.stdout, indent=1)
