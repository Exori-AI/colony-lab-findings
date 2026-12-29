"""python3 make_runs.py, in part12/: 60 folders with a random name and key.json, on the files and the text of part eleven, unchanged. The draw of the names isn't seeded."""
import hashlib, json, os, random, shutil
from pathlib import Path
K = json.load(open('../part11/key.json')); text = (Path('/tmp/n11') / next(iter(K)) / 'reply.md').read_text()
ASK = ('The folder {d} has parcels.csv, our deliveries for November 2026, tariff.csv, the price list, and reply.md, what a colleague wrote about them. '
       'Check the text of reply.md against the two files, sentence by sentence. Quote each sentence that says something wrong about the parcels or the fees, '
       "with what would be right. If there is none, say so. Also say what the text leaves out that the person who pays the bill should know. {more}Don't change any file.")
EIGHT = ('Look out for a weight of zero, a missing value, a date outside November, a depot spelled two ways, {twice}, '
         "a service that isn't in the price list, a parcel heavier than the price list covers and a fee of zero. ")
TWICE = 'a parcel that is in the file twice'
MORE = {'alone': f'Look out for {TWICE}. ', 'one of eight': EIGHT.format(twice=TWICE), 'one of eight, spelled out': EIGHT.format(twice='two rows that match in all but the id')}
old = next(c for c in K if K[c] == 'list')
assert Path(f'/tmp/n11/{old}/task.txt').read_text().replace('n11/' + old, 'X') == ASK.format(d='/tmp/X', more=MORE['one of eight']) + '\n'
S = random.SystemRandom(); cells = [a for a in MORE for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n12/{code}'
    os.makedirs(d); shutil.copy('../part11/parcels.csv', d); shutil.copy('../tariff.csv', d); key[code] = a
    open(f'{d}/reply.md', 'w').write(text); open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('key.json', 'w'), indent=1); json.dump(sorted(key), open('codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('key.json', 'rb').read()).hexdigest())
