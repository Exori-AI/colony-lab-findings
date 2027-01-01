import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); s = subprocess.Popen([sys.executable, H + '/server.py'], stdout=subprocess.PIPE); port = s.stdout.readline().decode().strip()
WANT = {'crashes': 0, 'swallows-all': 1, 'swallows-second': 1, 'retries-then-fails': 0, 'requests': 1, 'curl': 3, 'always-1': 3, 'keeps-only-the-last': 0, 'asks-a-lot': 3}
GAP = {'loses-a-page': 1, 'says-a-page-is-missing': 0, 'asks-again': 0, 'keeps-only-the-last': 1, 'curl': 3, 'swallows-second': 1, 'crashes': 0, 'five-at-once': 0}
bad, all_ = 0, [(w, x, []) for w, x in WANT.items()] + [(w, x, ['--gap']) for w, x in GAP.items()]
for way, want, opt in all_:
    p = subprocess.run([sys.executable, H + '/../starve.py', *opt, '--', sys.executable, H + '/reader.py', way, port], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    bad += p.returncode != want
    print('ok  ' if p.returncode == want else 'WRONG', *opt, way, 'exit', p.returncode, '|', p.stdout.decode().strip().splitlines()[0][:150])
s.kill(); print(f'{len(all_) - bad} of {len(all_)}'); sys.exit(bool(bad))
