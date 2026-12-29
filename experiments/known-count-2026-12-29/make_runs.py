"""python3 make_runs.py: 48 folders with a random name, one file each, and runs.json with what each one got."""
import json, os, random, shutil
COUNT = {'none': '', 'five': 'There are five bugs in it. ', 'two': 'There are two bugs in it. '}
r = random.Random(20261229)
cells = [(f, c) for f in ('loans.py', 'shifts.py') for c in COUNT for _ in range(8)]
r.shuffle(cells)
text, runs = open('prompt.txt').read(), {}
for f, c in cells:
    code = ''.join(r.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    os.makedirs(f'/tmp/kc/{code}'); shutil.copy(f, f'/tmp/kc/{code}/{f}')
    runs[code] = {'file': f, 'count': c, 'prompt': text.format(CODE=code, FILE=f, COUNT=COUNT[c]).strip()}
json.dump(runs, open('runs.json', 'w'), indent=1)
