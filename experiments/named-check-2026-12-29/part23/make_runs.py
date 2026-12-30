"""python3 make_runs.py --go, in part23/: the page's sentences 1 and 2, with and without its fourth, pasted as they stand there. Without --go it only prints the two tasks."""
import hashlib, json, os, random, re, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent; E = H.parent
src = (E / 'part12/make_runs.py').read_text(); ns = {}
exec(src[src.index('ASK = '):src.index('old = ')], ns); ASK = ns['ASK']
FOURTH = ('Look out for two rows that differ only in the parcel number and one other column. If you find such rows, say which of them to check before paying and which not. '
          'I have time to check up to three pairs of rows that differ only like that, so say which, and fewer than three if fewer are worth it. ')
# The page had these words until 2026-12-30, after the runs. Until then an assert here compared the two.
MORE = {'with the fourth': FOURTH, 'without': ''}
if '--go' not in sys.argv:
    for a in MORE: print(a + ':', ASK.format(d='/tmp/n23/CODE', more=MORE[a]))
    sys.exit()
S = random.SystemRandom(); cells = [a for a in MORE for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n23/{code}'
    os.makedirs(d); shutil.copy(H / 'parcels.csv', d); shutil.copy(E / 'tariff.csv', d); key[code] = a
    shutil.copy(H / 'reply.md', d); open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('/tmp/n23-key.json', 'w'), indent=1); json.dump(sorted(key), open(H / 'codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('/tmp/n23-key.json', 'rb').read()).hexdigest())
