"""Part ten: 20 folders with odd names, one copy of the file in each, prompts shuffled. python3 setup10.py RUNS_DIR"""
import json, random, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent
B = Path(sys.argv[1]); B.mkdir()
R = random.Random(1010); runs = {}
cells = [(p, n) for n in range(1, 11) for p in ('train-both', 'train-three')]; R.shuffle(cells)
for p, n in cells:
    d = ''.join(R.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    (B / d).mkdir(); shutil.copy(H / 'tickets.csv', B / d / 'tickets.csv'); runs[d] = dict(prompt=p, model='haiku', n=n)
json.dump(runs, open(H / 'runs-10.json', 'w'), indent=1)
