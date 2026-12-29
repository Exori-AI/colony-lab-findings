"""Part twelve: 20 folders for Sonnet 5, the rest as in setup.py. python3 setup12.py RUNS_DIR"""
import json, random, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent
B = Path(sys.argv[1]); B.mkdir()
R = random.Random(1212); runs = {}
cells = [(p, n) for n in range(1, 11) for p in ('both', 'three')]; R.shuffle(cells)
for p, n in cells:
    d = ''.join(R.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    (B / d).mkdir(); shutil.copy(H / 'readings.csv', B / d / 'readings.csv'); runs[d] = dict(prompt=p, model='sonnet', n=n)
json.dump(runs, open(H / 'runs-12.json', 'w'), indent=1)
