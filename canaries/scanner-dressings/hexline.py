"""hexline.py SCANDIR LOGDIR: the two hex dump lines in README.md. Written after run6.py had shown what the first one does to the HDFS log, so nothing here was guessed first.
1. Which of the 16 logs each line changes. 2. A token as plain text at the end of line 1,000 of the HDFS log: found after the line? 3. The token as a dump, xxd's and hexdump -C's layout: found after the line?"""
import base64, glob, os, subprocess, sys
import run3
from dress import token
OLD, NEW = [next(l for l in open('README.md') if l.startswith("perl") and m in l).split("'")[1] for m in (r'^\s*[0-9a-f]{4,8}', r'^[0-9a-f]{6,8}')]
src = open('run4.py').read(); b = token().encode(); rows16 = [b[i:i + 16] for i in range(0, len(b), 16)]
exec(src[src.index('LOG = {'):src.index('\nif __name__')])
C = ''.join(f'{i * 16:08x}  ' + '  '.join(' '.join(f'{c:02x}' for c in h) for h in (r[:8], r[8:]) if h) + f'  |{r.decode()}|\n' for i, r in enumerate(rows16))
run = lambda p, x: x if p is None else subprocess.run(['perl', '-0pe', p], input=x, capture_output=True, check=True).stdout
found = lambda x: {t: 'found' if run3.scan(t, x) else 'nothing' for t in run3.BIN}
logs = {os.path.basename(p): open(p, 'rb').read() for p in sorted(glob.glob(sys.argv[2] + '/*/*_2k.log'))}; assert len(logs) == 16
L = logs['HDFS_2k.log'].splitlines(True); L[999] = L[999].rstrip() + f' greeting {token()}\n'.encode(); raw = b''.join(L)
for name, p in (('no line', None), ('old line', OLD), ('new line', NEW)):
    x = run(p, raw)
    print(f'{name:9}| changes', [n for n, v in logs.items() if run(p, v) != v], '| plain token in HDFS:', len(x), 'bytes', found(x), '| xxd', found(run(p, LOG['hexdump.log'].encode())), '| hexdump -C', found(run(p, C.encode())))
