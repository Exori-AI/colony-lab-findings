"""The mean per building that each run's cleaned file gives. Not planned in part eleven: written after I had read some of the messages. python3 means.py RUNS_DIR [RUNS_JSON] > means.json   (the table goes to stderr). Part twelve had it in the plan."""
import collections, csv, json, statistics, sys
from pathlib import Path
runs = json.load(open(sys.argv[2] if len(sys.argv) > 2 else Path(__file__).resolve().parent / 'runs.json')); out = {}
for d, run in runs.items():
    v = collections.defaultdict(list)
    for r in csv.DictReader(open(Path(sys.argv[1]) / d / 'readings.csv', encoding='utf-8-sig', newline='')):
        try: v[r['building'].strip()].append(float(r['litres']))
        except ValueError: v['no number'].append(0)      # a run may empty the cell and keep the row
    out[d] = dict(prompt=run['prompt'], means={b: round(statistics.mean(x), 1) for b, x in sorted(v.items()) if b not in ('?', 'no number')}, emptied=len(v['no number']))
for p in ('nothing', 'both', 'three'):
    for b in ('Library', 'Mill', 'North House', 'School', 'South House', 'Workshop'):
        print(p, b, sorted(f['means'].get(b) or -1 for f in out.values() if f['prompt'] == p), file=sys.stderr)
json.dump(out, sys.stdout, indent=1)
