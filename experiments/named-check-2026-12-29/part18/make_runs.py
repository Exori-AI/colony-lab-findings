"""python3 make_runs.py, in part18/: part fourteen's file, part sixteen's list with the line on any other column, with and without one more sentence. The draw of the names is not seeded."""
import hashlib, json, os, random, shutil
src = open('../part12/make_runs.py').read(); ns = {}
exec(src[src.index('ASK = '):src.index('old = ')], ns); ASK, LIST = ns['ASK'], ns['MORE']['one of eight']   # part twelve's wording, taken from its own script
OLD = 'a parcel that is in the file twice'; assert LIST.count(OLD) == 1
LINE = LIST.replace(OLD, 'two rows that differ only in the parcel number and one other column')
MORE = {'list only': LINE, 'asked which': LINE.rstrip() + ' If you find such rows, say which of them to check before paying and which not.' + (' ' if LINE.endswith(' ') else '')}
text = json.load(open('../part13/text.json'))
S = random.SystemRandom(); cells = [a for a in MORE for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n18/{code}'
    os.makedirs(d); shutil.copy('../part14/parcels.csv', d); shutil.copy('../tariff.csv', d); key[code] = a
    open(f'{d}/reply.md', 'w').write(text); open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('/tmp/n18-key.json', 'w'), indent=1); json.dump(sorted(key), open('codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('/tmp/n18-key.json', 'rb').read()).hexdigest())
