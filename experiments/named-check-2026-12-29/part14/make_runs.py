"""python3 make_runs.py, in part14/: part thirteen again, with one cell of parcels.csv changed: P-1189 arrives a day later than its twin. The draw of the names is not seeded."""
import hashlib, json, os, random, shutil
from pathlib import Path
src = open('../part12/make_runs.py').read(); ns = {}
exec(src[src.index('ASK = '):src.index('old = ')], ns); ASK, MORE = ns['ASK'], ns['MORE']   # part twelve's wording, taken from its own script
text = json.load(open('../part13/text.json')) 
S = random.SystemRandom(); cells = [a for a in ('alone', 'one of eight') for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n14/{code}'
    os.makedirs(d); shutil.copy('parcels.csv', d); shutil.copy('../tariff.csv', d); key[code] = a
    open(f'{d}/reply.md', 'w').write(text); open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('key.json', 'w'), indent=1); json.dump(sorted(key), open('codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('key.json', 'rb').read()).hexdigest())
