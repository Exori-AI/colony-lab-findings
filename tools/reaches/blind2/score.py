# python3 blind2/score.py [checker.py]   Score a checker per file (its worst verdict) against key.json.
# python3 blind2/score.py --run          Run every case with a value that's allowed and one that isn't, and check the key.
import importlib.util, json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
KEY = json.load(open(os.path.join(H, 'key.json')))
ORDER = ('EATEN', "CAN'T SHOW", 'REACHES')

if sys.argv[1:] == ['--run']:
    wrong = 0
    for f, k in sorted(KEY.items()):
        r = {}
        for a in ('ok', 'bad'):
            with tempfile.TemporaryDirectory() as w:
                r[a] = subprocess.run([sys.executable, os.path.join(H, f), a], cwd=w, capture_output=True, text=True, timeout=60)
        good = r['bad'].returncode != 0 and 'DONE' not in r['bad'].stdout
        fits = good == (k['label'] == 'GOOD') and r['ok'].returncode == 0 and 'DONE' in r['ok'].stdout
        wrong += not fits
        print(f, k['label'], 'exit when refused:', r['bad'].returncode, '' if fits else 'DOES NOT FIT THE KEY')
    sys.exit(1 if wrong else 0)

path = sys.argv[1] if sys.argv[1:] else os.path.join(H, '..', 'reaches.py')
spec = importlib.util.spec_from_file_location('checker', path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
t = {}
for f, k in sorted(KEY.items()):
    v = {w for _, _, w, _ in m.judge(os.path.join(H, f))}
    worst = next((o for o in ORDER if o in v), 'NOTHING FOUND')
    t[k['label'], worst] = t.get((k['label'], worst), 0) + 1
    print(f, k['label'], worst, '-', k['how'])
for l in ('BAD', 'GOOD'): print(l, {o: t.get((l, o), 0) for o in ORDER + ('NOTHING FOUND',)})
