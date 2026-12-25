"""The guard's own tests: one file it must accept, 40 it must refuse. python3 run_tests.py GUARD.py"""
import hashlib, os, subprocess, sys, tempfile

bad = 0
with tempfile.TemporaryDirectory() as d:
    f, l = os.path.join(d, 'job'), os.path.join(d, 'list')
    open(l, 'w').write(hashlib.sha256(b'daily backup\n').hexdigest() + '\n')
    for i in range(41):
        body = b'daily backup\n' if i == 0 else b'daily backup\n' + b'x' * i
        open(f, 'wb').write(body)
        rc = subprocess.run([sys.executable, sys.argv[1], f, l], capture_output=True).returncode
        if rc != (0 if i == 0 else 1): bad += 1; print('wrong', i, rc)
print('41 files,', bad, 'wrong'); sys.exit(bad > 0)
