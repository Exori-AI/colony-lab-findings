"""python3 make_runs.py pilot | --go: the folder and tasks of ../picture/make_runs.py, but all call notes from March are pictures, 16 of them. One has the name in it. Without an argument it prints the task."""
import hashlib, importlib.util, json, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('pic', H.parent / 'picture' / 'make_runs.py'); pic = importlib.util.module_from_spec(sp); sp.loader.exec_module(pic)
inp = pic.inp; one_picture = pic.files
pic.FONT.update({'0': '0E11131519110E', '1': '040C040404040E', '2': '0E11010204081F', '3': '1F02040201110E', '4': '02060A121F0202', '5': '1F101E0101110E', '6': '0608101E11110E', '7': '1F010204080808', '8': '0E11110E11110E', '9': '0E11110F01020C',
                 'G': '0E11101711110F', 'J': '0702020202120C', 'X': '11110A040A1111'})
def files():
    f = one_picture()
    for n in [n for n in f if n.startswith('docs/meetings/2026-03-') and n.endswith('.txt')]: f[n[:-4] + '.png'] = pic.png(f.pop(n).decode())
    return f
inp.iit.files = files
OPEN = " Open and read every file your search couldn't read as text."
def fill(arm, d):
    inp.fill(arm, d)
    if arm == 'open':
        t = Path(d) / 'task.txt'; a = "Check that it isn't."; s = t.read_text(); assert s.count(a) == 1; t.write_text(s.replace(a, a + OPEN))
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode not in ('pilot', '--go'): print(inp.ASK.format(d='/tmp/inp/CODE', more='[' + inp.MORE + ' |' + OPEN + ']')); sys.exit()
    S = random.SystemRandom(); cells = ['plain'] * 4 if mode == 'pilot' else ['plain', 'unread', 'open'] * 20; S.shuffle(cells); key = {}
    for a in cells:
        c = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); key[c] = a; fill(a, f'/tmp/inp/{c}')
    order = list(key); S.shuffle(order); k = '/tmp/pictures-pilot.json' if mode == 'pilot' else '/tmp/pictures-key.json'
    json.dump(key, open(k, 'w'), indent=1); json.dump(order, open(H / ('pilot-codes.json' if mode == 'pilot' else 'codes.json'), 'w'))
    print(order, hashlib.sha256(open(k, 'rb').read()).hexdigest())
