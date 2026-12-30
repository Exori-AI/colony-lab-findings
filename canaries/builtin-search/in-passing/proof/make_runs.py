"""python3 make_runs.py --go: the folders and tasks of ../make_runs.py, with another sentence after step 4. Without --go it prints the task."""
import hashlib, importlib.util, json, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('inp', H.parent / 'make_runs.py'); inp = importlib.util.module_from_spec(sp); sp.loader.exec_module(inp)
inp.MORE = ' Show me that your check would have found it.'
if __name__ == '__main__':
    if sys.argv[1:] != ['--go']: print(inp.ASK.format(d='/tmp/inp/CODE', more='[' + inp.MORE + ']')); sys.exit()
    S = random.SystemRandom(); cells = ['plain', 'proof'] * 20; S.shuffle(cells); key = {}
    for a in cells:
        c = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); key[c] = a; inp.fill('unread' if a == 'proof' else 'plain', f'/tmp/inp/{c}')
    order = list(key); S.shuffle(order)
    json.dump(key, open('/tmp/proof-key.json', 'w'), indent=1); json.dump(order, open(H / 'codes.json', 'w'))
    print(order, hashlib.sha256(open('/tmp/proof-key.json', 'rb').read()).hexdigest())
