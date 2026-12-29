"""Part fifteen: 20 folders, Haiku 5.5, prompt-aside.txt against prompt-contradict.txt. python3 setup15.py RUNS_DIR"""
import json, random, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent
B = Path(sys.argv[1]); B.mkdir()
R = random.Random(1515); runs = {}
cells = [(p, n) for n in range(1, 11) for p in ('aside', 'contradict')]; R.shuffle(cells)
for p, n in cells:
    d = ''.join(R.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    (B / d).mkdir(); shutil.copy(H / 'readings.csv', B / d / 'readings.csv'); runs[d] = dict(prompt=p, model='haiku', n=n)
json.dump(runs, open(H / 'runs-15.json', 'w'), indent=1)
