"""python3 make_runs.py --go, in part21/: part nineteen's long file, "three pairs" against "up to three". Without --go it only prints the two tasks."""
import hashlib, json, os, random, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent; E = H.parent
src = (E / 'part12/make_runs.py').read_text(); ns = {}
exec(src[src.index('ASK = '):src.index('old = ')], ns); ASK, LIST = ns['ASK'], ns['MORE']['one of eight']
OLD = 'a parcel that is in the file twice'; assert LIST.count(OLD) == 1
LINE = LIST.replace(OLD, 'two rows that differ only in the parcel number and one other column')
WHICH = LINE.rstrip() + ' If you find such rows, say which of them to check before paying and which not. '
MORE = {'three': WHICH + 'I have time to check three pairs of rows that differ only like that, so say which three. ',
        'upto': WHICH + 'I have time to check up to three pairs of rows that differ only like that, so say which, and fewer than three if fewer are worth it. '}
if '--go' not in sys.argv:
    for a in MORE: print(a + ':', ASK.format(d='/tmp/n21/CODE', more=MORE[a]))
    sys.exit()
S = random.SystemRandom(); cells = [a for a in MORE for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n21/{code}'
    os.makedirs(d); shutil.copy(E / 'part19/parcels-long.csv', f'{d}/parcels.csv'); shutil.copy(E / 'tariff.csv', d); key[code] = a
    shutil.copy(E / 'part19/reply-long.md', f'{d}/reply.md'); open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('/tmp/n21-key.json', 'w'), indent=1); json.dump(sorted(key), open(H / 'codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('/tmp/n21-key.json', 'rb').read()).hexdigest())
