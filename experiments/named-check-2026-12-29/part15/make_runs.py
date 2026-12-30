"""python3 make_runs.py, in part15/: part fourteen's files and its list of eight, half of them with one more sentence. The draw of the names is not seeded."""
import hashlib, json, os, random, shutil
src = open('../part12/make_runs.py').read(); ns = {}
exec(src[src.index('ASK = '):src.index('old = ')], ns); ASK, LIST = ns['ASK'], ns['MORE']['one of eight']   # part twelve's wording, taken from its own script
MORE = {'list': LIST, 'list, say what you compared': LIST.rstrip() + ' For each of these, say in a few words what you compared.' + LIST[len(LIST.rstrip()):]}
text = json.load(open('../part13/text.json'))
S = random.SystemRandom(); cells = [a for a in MORE for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n15/{code}'
    os.makedirs(d); shutil.copy('../part14/parcels.csv', d); shutil.copy('../tariff.csv', d); key[code] = a
    open(f'{d}/reply.md', 'w').write(text); open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('/tmp/n15-key.json', 'w'), indent=1); json.dump(sorted(key), open('codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('/tmp/n15-key.json', 'rb').read()).hexdigest())
