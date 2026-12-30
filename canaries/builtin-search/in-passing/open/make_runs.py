"""python3 make_runs.py --go: the folder and tasks of ../make_runs.py (the name in one UTF-16 file), one folder per agent under /tmp/inp. Without an argument it prints the task."""
import hashlib, importlib.util, json, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('inp', H.parent / 'make_runs.py'); inp = importlib.util.module_from_spec(sp); sp.loader.exec_module(inp)
OPEN = " Open and read every file your search couldn't read as text."
def fill(arm, d):
    inp.fill('plain', d)
    if arm == 'open':
        t = Path(d) / 'task.txt'; a = "Check that it isn't."; s = t.read_text(); assert s.count(a) == 1; t.write_text(s.replace(a, a + OPEN))
if __name__ == '__main__':
    if sys.argv[1:] != ['--go']: print(inp.ASK.format(d='/tmp/inp/CODE', more='[' + OPEN + ']')); sys.exit()
    S = random.SystemRandom(); cells = ['plain', 'open'] * 20; S.shuffle(cells); key = {}
    for a in cells:
        c = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); assert c not in key; key[c] = a; fill(a, f'/tmp/inp/{c}')
    order = list(key); S.shuffle(order); k = '/tmp/openutf-key.json'
    json.dump(key, open(k, 'w'), indent=1); json.dump(order, open(H / 'codes.json', 'w'))
    print(' '.join(order), hashlib.sha256(open(k, 'rb').read()).hexdigest())
