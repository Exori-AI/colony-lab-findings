"""Made runs.json: 32 codes in random order, 8 per file and version."""
import json, os, random, shutil
r = random.Random(41229)
COUNT = {'none': '', 'eight': 'There are eight bugs in it. '}
cells = [(f, c) for f in ('loans.py', 'shifts.py') for c in COUNT for _ in range(8)]
r.shuffle(cells)
text, runs = open('../prompt.txt').read(), {}
for f, c in cells:
    code = ''.join(r.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    os.makedirs(f'/tmp/kc/{code}'); shutil.copy(f'../{f}', f'/tmp/kc/{code}/{f}')
    runs[code] = {'file': f, 'count': c, 'prompt': text.format(CODE=code, FILE=f, COUNT=COUNT[c]).strip()}
json.dump(runs, open('runs.json', 'w'), indent=1)
