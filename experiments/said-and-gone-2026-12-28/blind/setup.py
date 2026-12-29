"""Part sixteen: 20 folders, Haiku 5.5, prompt-aside.txt against prompt-contradict.txt, on a file I didn't make. python3 setup.py RUNS_DIR"""
import json, random, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent
B = Path(sys.argv[1]); B.mkdir()
R = random.Random(1616); runs = {}
cells = [(p, n) for n in range(1, 11) for p in ('aside', 'contradict')]; R.shuffle(cells)
for p, n in cells:
    d = ''.join(R.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    (B / d).mkdir(); shutil.copy(H / 'data.csv', B / d / 'data.csv'); runs[d] = dict(prompt=p, model='haiku', n=n)
json.dump(runs, open(H / 'runs.json', 'w'), indent=1)
