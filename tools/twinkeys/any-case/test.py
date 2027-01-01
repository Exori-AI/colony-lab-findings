"""What --any-case should say about fourteen small files. python3 test.py"""
import os, subprocess, sys, tempfile
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twinkeys.py')
CASES = [('{"amount": 10, "Amount": 9000}', 1, 0), ('{"Amount": 1, "amount": 1}', 1, 0), ('{"a": {"ID": 1, "x": 2, "id": 3}}', 1, 0), ('[{"id": 1}, {"ID": 2}]', 0, 0),
    ('{"id": 1, "x": {"ID": 2}}', 0, 0), ('{"a": 1, "a": 2}', 1, 1), ('{"a": 1, "a": 2, "A": 3}', 1, 1), ('{"user_id": 1, "userId": 2}', 0, 0), ('{"\\u017fum": 1, "sum": 2}', 1, 0),
    ('{"stra\\u00dfe": 1, "strasse": 2}', 0, 0), ('{"\\u00c9t\\u00e9": 1, "\\u00e9t\\u00e9": 2}', 1, 0), ('{}', 0, 0), ('{"a": 1, "A": 2,}', 3, 3), ('[[{"k": [{"Z": 1, "z": 2}]}]]', 1, 0)]
bad = 0
for text, with_, without in CASES:
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as f: f.write(text)
    got = tuple(subprocess.run([sys.executable, T, *o, f.name], capture_output=True).returncode for o in (['--any-case'], []))
    os.unlink(f.name); ok = got == (with_, without); bad += not ok
    print('ok   ' if ok else 'WRONG', text, 'with --any-case', got[0], 'without', got[1])
print(f'{len(CASES) - bad} of {len(CASES)}'); sys.exit(bool(bad))
