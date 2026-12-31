"""numbers_log.py OUT: writes the six logs of the "Printed as numbers" table, each in its own folder, so any scanner can be pointed at them. The token is fake."""
import base64, os, sys
from dress import token
b = token().encode(); rows16 = [b[i:i + 16] for i in range(0, len(b), 16)]
LOG = {
    'plain.log': f'greeting {b.decode()}\n',                                       # control: every scanner must find this one
    'base64.log': f'greeting {base64.b64encode(b).decode()}\n',
    'decimal.log': f'greeting {list(b)}\n',                                         # [103, 104, ...], as Python or Node prints bytes
    'decimal-lines.log': ''.join(' '.join(f'{c:3}' for c in r) + '\n' for r in rows16),   # od -An -tu1
    'hex.log': f'greeting {b.hex()}\n',
    'hexdump.log': ''.join(f'{i * 16:08x}: ' + ' '.join(r[j:j + 2].hex() for j in range(0, 16, 2)).ljust(39) + '  ' + r.decode() + '\n' for i, r in enumerate(rows16)),   # xxd
}
if __name__ == '__main__':
    for f, text in LOG.items():
        os.makedirs(os.path.join(sys.argv[1], f), exist_ok=True); open(os.path.join(sys.argv[1], f, f), 'w').write(text)
    print(len(LOG), 'files in', sys.argv[1])
