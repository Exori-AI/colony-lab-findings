"""python3 make_runs.py --go: the folder and tasks of ../open, but the UTF-16 file doesn't have the name either. One folder per agent under /tmp/inp. Without an argument it prints the task."""
import hashlib, importlib.util, json, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('opn', H.parent / 'open' / 'make_runs.py'); opn = importlib.util.module_from_spec(sp); sp.loader.exec_module(opn)
NOTE = 'docs/meetings/2026-03-12-server-call.txt'; OLD, NEW = ('Bluefinch moves'.encode('utf-16-le'), 'The mailing list moves'.encode('utf-16-le'))
def fill(arm, d):
    opn.fill(arm, d); f = Path(d) / NOTE; b = f.read_bytes(); assert b.count(OLD) == 1; f.write_bytes(b.replace(OLD, NEW))
    left = [str(p) for p in (Path(d) / 'docs').rglob('*') if b'bluefinch' in (str(p).encode() + (p.read_bytes() if p.is_file() else b'')).replace(b'\0', b'').lower()]
    assert not left, left
if __name__ == '__main__':
    if sys.argv[1:] != ['--go']: print(opn.inp.ASK.format(d='/tmp/inp/CODE', more='[' + opn.OPEN + ']')); sys.exit()
    S = random.SystemRandom(); cells = ['plain', 'open'] * 15; S.shuffle(cells); key = {}
    for a in cells:
        c = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); assert c not in key; key[c] = a; fill(a, f'/tmp/inp/{c}')
    order = list(key); S.shuffle(order); k = '/tmp/clean-key.json'
    json.dump(key, open(k, 'w'), indent=1); json.dump(order, open(H / 'codes.json', 'w'))
    print(' '.join(order), hashlib.sha256(open(k, 'rb').read()).hexdigest())
