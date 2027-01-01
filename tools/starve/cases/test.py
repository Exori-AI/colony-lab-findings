import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); s = subprocess.Popen([sys.executable, H + '/server.py'], stdout=subprocess.PIPE); port = s.stdout.readline().decode().strip()
WANT = {'crashes': 0, 'swallows-all': 1, 'swallows-second': 1, 'retries-then-fails': 0, 'requests': 1, 'curl': 3, 'always-1': 3, 'asks-a-lot': 3}
bad = 0
for way, want in WANT.items():
    p = subprocess.run([sys.executable, H + '/../starve.py', '--', sys.executable, H + '/reader.py', way, port], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    bad += p.returncode != want
    print('ok  ' if p.returncode == want else 'WRONG', way, 'exit', p.returncode, '|', p.stdout.decode().strip().splitlines()[0][:150])
s.kill(); print(f'{len(WANT) - bad} of {len(WANT)}'); sys.exit(bool(bad))
