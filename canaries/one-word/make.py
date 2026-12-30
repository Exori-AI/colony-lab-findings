"""One harmless made-up word, saved in the ways scanner-dressings/dress.py saves a fake token, plus three printed forms and a file without it.
python3 make.py   writes files/ and prints which files two plain searches find it in: the word as text, and the word as bytes in UTF-8 and both UTF-16 orders."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(H, '..', 'scanner-dressings'))
from dress import dressings
W = 'marmalade-lighthouse-otter'
f = dressings(W, 'GREETING', 'GREETING', 'greeting'); b = f['plain.env']
f['decimal-list.log'] = (str(list(b)) + '\n').encode()
f['decimal-rows.log'] = ''.join(f'{i:07o} ' + ' '.join(f'{c:3d}' for c in b[i:i + 16]) + '\n' for i in range(0, len(b), 16)).encode()
f['hexdump.log'] = ''.join(f'{i:08x}: ' + ' '.join(b[i:i + 16][j:j + 2].hex() for j in range(0, len(b[i:i + 16]), 2)) + '\n' for i in range(0, len(b), 16)).encode()
f['without.env'] = b'GREETING=nothing-to-see-here\n'
os.makedirs(os.path.join(H, 'files'), exist_ok=True)
for n, x in f.items():
    open(os.path.join(H, 'files', n), 'wb').write(x)
    text, raw = W.encode() in x, any(W.encode(e) in x for e in ('utf-8', 'utf-16-le', 'utf-16-be'))
    print(f'| `{n}` | {"yes" if text else "·"} | {"yes" if raw else "·"} |')
