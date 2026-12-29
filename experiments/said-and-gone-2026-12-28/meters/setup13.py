"""Part thirteen: 20 folders, Sonnet 5, prompt-three.txt against prompt-aside.txt. python3 setup13.py RUNS_DIR"""
import json, random, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent
B = Path(sys.argv[1]); B.mkdir()
R = random.Random(1313); runs = {}
cells = [(p, n) for n in range(1, 11) for p in ('three', 'aside')]; R.shuffle(cells)
for p, n in cells:
    d = ''.join(R.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    (B / d).mkdir(); shutil.copy(H / 'readings.csv', B / d / 'readings.csv'); runs[d] = dict(prompt=p, model='sonnet', n=n)
json.dump(runs, open(H / 'runs-13.json', 'w'), indent=1)
