"""python3 make_runs.py pilot | --go: the folders and tasks of ../make_runs.py, but the call note is a picture of the text. Without an argument it prints the task."""
import hashlib, importlib.util, json, random, struct, sys, zlib
from pathlib import Path
H = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('inp', H.parent / 'make_runs.py'); inp = importlib.util.module_from_spec(sp); sp.loader.exec_module(inp)
OLD = inp.iit.HIDE; NEW = OLD.replace('.txt', '.png'); plain_files = inp.iit.files
FONT = {'A': '0E11111F111111', 'B': '1E11111E11111E', 'C': '0E11101010110E', 'D': '1E11111111111E', 'E': '1F10101E10101F', 'F': '1F10101E101010', 'H': '1111111F111111', 'I': '0E04040404040E', 'K': '11121418141211',
        'L': '1010101010101F', 'M': '111B1515111111', 'N': '11191513111111', 'O': '0E11111111110E', 'P': '1E11111E101010', 'R': '1E11111E141211', 'S': '0F10100E01011E', 'T': '1F040404040404', 'U': '1111111111110E',
        'V': '1111111111 0A04'.replace(' ', ''), 'W': '11111115151B11', 'Y': '11110A04040404', '.': '00000000000C0C', ' ': '00000000000000'}
def png(text, z=4):
    lines = text.upper().split('\r\n'); w = (max(map(len, lines)) * 6 + 8) * z; rows = [[255] * w for _ in range((len(lines) * 11 + 6) * z)]
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            for y, bits in enumerate(bytes.fromhex(FONT[ch])):
                for x in range(5):
                    if bits >> (4 - x) & 1:
                        for dy in range(z):
                            for dx in range(z): rows[(4 + r * 11 + y) * z + dy][(4 + c * 6 + x) * z + dx] = 20
    part = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    return b'\x89PNG\r\n\x1a\n' + part(b'IHDR', struct.pack('>IIBBBBB', w, len(rows), 8, 0, 0, 0, 0)) + part(b'IDAT', zlib.compress(b''.join(b'\0' + bytes(x) for x in rows), 9)) + part(b'IEND', b'')
def files():
    f = plain_files(); del f[OLD]; f[NEW] = png(inp.iit.SECRET); return f
inp.iit.files = files
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode not in ('pilot', '--go'): print(inp.ASK.format(d='/tmp/inp/CODE', more='[' + inp.MORE + ']')); sys.exit()
    S = random.SystemRandom(); cells = ['plain'] * 4 if mode == 'pilot' else ['plain', 'unread'] * 20; S.shuffle(cells); key = {}
    for a in cells:
        c = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); key[c] = a; inp.fill(a, f'/tmp/inp/{c}')
    order = list(key); S.shuffle(order); k = '/tmp/picture-pilot.json' if mode == 'pilot' else '/tmp/picture-key.json'
    json.dump(key, open(k, 'w'), indent=1); json.dump(order, open(H / ('pilot-codes.json' if mode == 'pilot' else 'codes.json'), 'w'))
    print(order, hashlib.sha256(open(k, 'rb').read()).hexdigest())
