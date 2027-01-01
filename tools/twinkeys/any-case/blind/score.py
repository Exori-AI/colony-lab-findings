"""Go's answer (judge.txt, from judge.go) against twinkeys --any-case, one file per case. python3 score.py"""
import json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
cases = json.load(open(os.path.join(H, 'cases.json'), encoding='utf-8'))
go = dict(l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'judge.txt'), encoding='utf-8') if not l.startswith('#'))
right = n = writer = 0
for c in cases:
    g = go[c['name']]
    if g == 'tag not usable': print('skip ', c['name'], '(Go takes no such tag)'); continue
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as f: json.dump({c['a']: 1, c['b']: 2}, f)
    rc = subprocess.run([sys.executable, os.path.join(H, '..', '..', 'twinkeys.py'), '--any-case', f.name], capture_output=True).returncode
    os.unlink(f.name); n += 1; ok = rc == (1 if g == 'true' else 0); right += ok; writer += c['same'] == (g == 'true')
    print('ok   ' if ok else 'WRONG', c['name'], json.dumps([c['a'], c['b']]), 'Go fills it:', g, '| twinkeys exit', rc)
print(f"{right} of {n}; the writer's own guesses about Go: {writer} of {n}"); sys.exit(right != n)
