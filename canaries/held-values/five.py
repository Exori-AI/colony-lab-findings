"""The plain version of the idea, to compare with: five exact spellings of each secret, searched as they are. python3 five.py SECRETS.env FILE ..."""
import base64, sys
held = dict(l.rstrip('\n').split('=', 1) for l in open(sys.argv[1]) if '=' in l); n = 0
for p in sys.argv[2:]:
    t = open(p, 'rb').read().decode('latin1')
    for name, s in held.items():
        b = s.encode(); f = {'raw': s, 'base64': base64.b64encode(b).decode().rstrip('='), 'hex': b.hex(), 'decimal list': ', '.join(map(str, b)), 'backwards': s[::-1]}
        hit = [k for k, v in f.items() if v in t]
        if hit: n += 1; print(name, p, hit)
print(n, 'found in', len(sys.argv) - 2, 'files')
