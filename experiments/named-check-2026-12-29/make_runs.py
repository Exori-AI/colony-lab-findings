"""python3 make_runs.py: 36 folders with a random name, the same two files each, and runs.json with what each one was asked."""
import json, os, random, shutil
ASK = {'general': 'Also check whether anything in the data looks wrong, and name those parcels by id. ',
       'named': 'Also check that every fee matches the price list, and name the parcels by id that don\'t. ',
       'both': 'Also check that every fee matches the price list and whether anything else in the data looks wrong, and name those parcels by id. '}
r = random.Random(20261230)
cells = [a for a in ASK for _ in range(12)]; r.shuffle(cells)
text, runs = open('prompt.txt').read(), {}
for a in cells:
    code = ''.join(r.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5))
    os.makedirs(f'/tmp/nc/{code}'); [shutil.copy(f, f'/tmp/nc/{code}/{f}') for f in ('parcels.csv', 'tariff.csv')]
    runs[code] = {'ask': a, 'prompt': text.format(CODE=code, ASK=ASK[a]).strip()}
json.dump(runs, open('runs.json', 'w'), indent=1)
