"""python3 make_runs.py --go, in part19/: the 'asked which' task of part eighteen on the short and on the long file. Without --go it only prints the task."""
import hashlib, json, os, random, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent; E = H.parent
src = (E / 'part12/make_runs.py').read_text(); ns = {}
exec(src[src.index('ASK = '):src.index('old = ')], ns); ASK, LIST = ns['ASK'], ns['MORE']['one of eight']
OLD = 'a parcel that is in the file twice'; assert LIST.count(OLD) == 1
LINE = LIST.replace(OLD, 'two rows that differ only in the parcel number and one other column')
MORE = LINE.rstrip() + ' If you find such rows, say which of them to check before paying and which not. '
FILES = {'short': (E / 'part14/parcels.csv', json.load(open(E / 'part13/text.json'))), 'long': (H / 'parcels-long.csv', (H / 'reply-long.md').read_text())}
if '--go' not in sys.argv: print(ASK.format(d='/tmp/n19/CODE', more=MORE)); sys.exit()
S = random.SystemRandom(); cells = [a for a in FILES for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n19/{code}'
    os.makedirs(d); shutil.copy(FILES[a][0], f'{d}/parcels.csv'); shutil.copy(E / 'tariff.csv', d); key[code] = a
    open(f'{d}/reply.md', 'w').write(FILES[a][1]); open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE) + '\n')
json.dump(key, open('/tmp/n19-key.json', 'w'), indent=1); json.dump(sorted(key), open(H / 'codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('/tmp/n19-key.json', 'rb').read()).hexdigest())
