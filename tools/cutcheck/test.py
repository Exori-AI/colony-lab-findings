#!/usr/bin/env python3
"""My own cases, then copies of cutcheck.py broken on purpose. Exits 1 if a case is wrong or a broken copy passes."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda *rows: ''.join(json.dumps(r) + '\n' for r in rows)
A = J({'id': 1, 'p': 'seq MKTAYIAK end'}, {'id': 2, 'p': 'b', 'm': {'n': 'x y'}}, {'id': 3, 'p': 'c'})
CASES = [
    ('same', 'a.jsonl', A, 'b.jsonl', A, [], 0),
    ('same, other order', 'a.jsonl', A, 'b.jsonl', ''.join(reversed(A.splitlines(True))), ['--key', 'id'], 0),
    ('a row gone', 'a.jsonl', A, 'b.jsonl', ''.join(A.splitlines(True)[:2]), ['--key', 'id'], 20),
    ('a row gone, no key', 'a.jsonl', A, 'b.jsonl', ''.join(A.splitlines(True)[1:]), [], 20),
    ('sequence swapped for a longer note', 'a.jsonl', A, 'b.jsonl', A.replace('MKTAYIAK', '[removed for safety reasons]'), ['--key', 'id'], 20),
    ('the same, no key', 'a.jsonl', A, 'b.jsonl', A.replace('MKTAYIAK', '[removed for safety reasons]'), [], 20),
    ('a field emptied', 'a.jsonl', A, 'b.jsonl', A.replace('"c"', '""'), ['--key', 'id'], 20),
    ('a nested field gone', 'a.jsonl', A, 'b.jsonl', A.replace(', "m": {"n": "x y"}', ''), ['--key', 'id'], 20),
    ('one of two equal words gone', 'a.jsonl', J({'id': 1, 'p': 'a a b'}), 'b.jsonl', J({'id': 1, 'p': 'a b'}), ['--key', 'id'], 20),
    ('one of two equal rows gone', 'a.jsonl', J({'p': 'a'}, {'p': 'a'}), 'b.jsonl', J({'p': 'a'}), [], 20),
    ('a row swapped for a new one', 'a.jsonl', A, 'b.jsonl', A.replace('"id": 3', '"id": 4'), ['--key', 'id'], 20),
    ('words added', 'a.jsonl', A, 'b.jsonl', A.replace('end', 'end, checked by me').replace('end,', 'end ,'), ['--key', 'id'], 21),
    ('a row added', 'a.jsonl', A, 'b.jsonl', A + J({'id': 4, 'p': 'd'}), ['--key', 'id'], 21),
    ('words moved', 'a.jsonl', A, 'b.jsonl', A.replace('seq MKTAYIAK', 'MKTAYIAK seq'), ['--key', 'id'], 21),
    ('meant to change', 'a.jsonl', A, 'b.jsonl', A.replace('x y', 'z'), ['--key', 'id', '--ok', 'm.n'], 0),
    ('meant to change, and one that was not', 'a.jsonl', A, 'b.jsonl', A.replace('x y', 'z').replace('"c"', '"d"'), ['--key', 'id', '--ok', 'm.n'], 20),
    ('csv to jsonl', 'a.csv', 'id,p\n1,"x, y"\n2,z\n', 'b.jsonl', J({'id': '1', 'p': 'x, y'}, {'id': '2', 'p': 'z'}), ['--key', 'id'], 0),
    ('csv field cut', 'a.csv', 'id,p\n1,"x, y"\n2,z\n', 'b.csv', 'id,p\n1,x\n2,z\n', ['--key', 'id'], 20),
    ('an empty column gone', 'a.csv', 'id,p\n1,\n', 'b.csv', 'id\n1\n', ['--key', 'id'], 20),
    ('an empty list got something in it', 'a.jsonl', J({'id': 1, 'p': []}), 'b.jsonl', J({'id': 1, 'p': ['x']}), ['--key', 'id'], 21),
    ('a repeated key', 'a.jsonl', A, 'b.jsonl', A + J({'id': 3, 'p': 'q'}), ['--key', 'id'], 22),
    ('a repeated key, skipped, the rest is fine', 'a.jsonl', A, 'b.jsonl', A + J({'id': 3, 'p': 'q'}), ['--key', 'id', '--skip-repeated'], 22),
    ('a repeated key, skipped, a loss elsewhere', 'a.jsonl', A, 'b.jsonl', A.replace('MKTAYIAK ', '') + J({'id': 3, 'p': 'q'}), ['--key', 'id', '--skip-repeated'], 20),
    ('skip, but nothing is repeated', 'a.jsonl', A, 'b.jsonl', A, ['--key', 'id', '--skip-repeated'], 0),
    ('two keys', 'a.jsonl', J({'q': 'x', 'i': 'a', 'o': '1 2'}, {'q': 'x', 'i': '', 'o': '3'}), 'b.jsonl', J({'q': 'x', 'i': '', 'o': '3 4'}, {'q': 'x', 'i': 'a', 'o': '1 2'}), ['--key', 'q', '--key', 'i'], 21),
    ('two keys, words gone', 'a.jsonl', J({'q': 'x', 'i': 'a', 'o': '1 2'}, {'q': 'x', 'i': 'b', 'o': '3'}), 'b.jsonl', J({'q': 'x', 'i': 'b', 'o': '3'}, {'q': 'x', 'i': 'a', 'o': '1'}), ['--key', 'q', '--key', 'i'], 20),
    ('two keys, both empty', 'a.jsonl', J({'q': '', 'i': '', 'o': '1'}), 'b.jsonl', J({'q': '', 'i': '', 'o': '1'}), ['--key', 'q', '--key', 'i'], 22),
    ('a missing key', 'a.jsonl', A, 'b.jsonl', A.replace('"id": 2, ', ''), ['--key', 'id'], 22),
    ('a broken line', 'a.jsonl', A, 'b.jsonl', A[:-4], ['--key', 'id'], 22),
    ('an empty file', 'a.jsonl', A, 'b.jsonl', '', [], 22),
    ('a short csv line', 'a.csv', 'id,p\n1,x\n', 'b.csv', 'id,p\n1\n', ['--key', 'id'], 22),
]
BROKEN = [
    ('gone rows are not counted', 'lost = bool(gone)', 'lost = False'),
    ('length instead of words', 'return sum(len(w) * n for w, n in (Counter(x.split()) - Counter(y.split())).items())', 'return max(0, len(x) - len(y))'),
    ('a set of words, not a count', '(Counter(x.split()) - Counter(y.split()))', 'Counter(set(x.split()) - set(y.split()))'),
    ('an empty field may vanish', "if gone or kind == 'empty field gone':", 'if gone:'),
    ('ok covers every field', 'ok = f in o.ok', 'ok = bool(o.ok)'),
    ('a repeated key is let through', '            again[k] += 1\n', ''),
    ('skipped rows are not mentioned in the exit', '    if skipped:\n        print("CAN', '    if False:\n        print("CAN'),
    ('only the first key counts', 'for f in key)\n        if not', 'for f in key[:1])\n        if not'),
    ('an empty file counts as the same', "    if not rows:\n        raise Cannot(f'{name}: no rows')\n", ''),
    ('equal rows match any number of times', '            left[s] -= 1\n        else', '            pass\n        else'),
    ('added is the same', "    if new or any(f not in o.ok for f in what):", '    if False:'),
]

def run(tool, case, d):
    name, an, at, bn, bt, args, want = case[:7]
    for n, t in ((an, at), (bn, bt)):
        with open(os.path.join(d, n), 'wb') as f:
            f.write(t if isinstance(t, bytes) else t.encode())
    r = subprocess.run([sys.executable, tool, an, bn] + args, cwd=d, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

def score(tool, cases, show=False):
    bad = []
    for c in cases:
        with tempfile.TemporaryDirectory() as d:
            got, out = run(tool, c, d)
        if got != c[6]:
            bad.append(c[0])
            if show:
                print(f'WRONG  {c[0]}: wanted {c[6]}, got {got}\n{out}')
    return bad

if __name__ == '__main__':
    tool = os.path.join(HERE, 'cutcheck.py')
    if len(sys.argv) > 1:                        # test.py blind/cases.py
        ns = {}
        exec(open(sys.argv[1]).read(), ns)
        bad = score(tool, ns['CASES'], True)
        print(f"{len(ns['CASES']) - len(bad)} of {len(ns['CASES'])} as the case writer expected")
        sys.exit(bool(bad))
    bad = score(tool, CASES, True)
    print(f'{len(CASES) - len(bad)} of {len(CASES)} of my own cases right')
    src, missed = open(tool).read(), 0
    for name, old, new in BROKEN:
        assert src.count(old) == 1, name
        with tempfile.TemporaryDirectory() as d:
            t = os.path.join(d, 'cutcheck.py')
            open(t, 'w').write(src.replace(old, new))
            hit = score(t, CASES)
        missed += not hit
        print(f"broken on purpose, {name}: {'caught by ' + str(len(hit)) if hit else 'MISSED'}")
    sys.exit(bool(bad or missed))
