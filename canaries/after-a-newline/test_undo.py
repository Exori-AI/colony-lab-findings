"""python3 test_undo.py   Each case: a file's bytes, a line that must come out on its own, the exit code."""
import json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); K = 'gh' + 'p_x'
CASES = [
    ('after an escaped line break', json.dumps({'a': 'one\n' + K}).encode(), K, 0),
    ('after an escaped tab, tab kept', json.dumps({'a': 'one\t' + K}).encode(), 'one\t' + K, 0),
    ('written as \\u003d', ('{"a": "t\\u003d%s"}' % K).encode(), 't=' + K, 0),
    ('as a key, not a value', json.dumps({K: 1}).encode(), K, 0),
    ('JSON inside JSON', json.dumps({'a': json.dumps({'b': 'one\n' + K})}).encode(), K, 0),
    ('second line of JSONL', b'{"a": 1}\n' + json.dumps(['one\n' + K]).encode(), K, 0),
    ('pretty-printed over many lines', json.dumps({'a': ['one\n' + K]}, indent=2).encode(), K, 0),
    ('a line that is not JSON', (K + '\n{"a": 1}\n').encode(), K, 0),
    ('bytes that are not UTF-8', b'{"a": "\xe9\\n' + K.encode() + b'"}', K, 0),
    ('half an emoji', ('{"a": "\\ud83d\\n%s"}' % K).encode(), K, 0),
    ('UTF-16 is refused, not garbled', ('{"a": "' + K + '"}').encode('utf-16'), None, 2),
    ('no such file', None, None, 2),
]
bad = 0
for name, data, want, rc in CASES:
    with tempfile.TemporaryDirectory() as d:
        if data is not None: open(d + '/f', 'wb').write(data)
        r = subprocess.run([sys.executable, H + '/undo.py', d + '/f'], capture_output=True)
        ok = r.returncode == rc and (want is None or want.encode() in r.stdout.split(b'\n'))
        bad += not ok; print('ok  ' if ok else 'FAIL', name, '' if ok else (r.returncode, r.stdout, r.stderr[-300:]))
print(len(CASES) - bad, 'of', len(CASES)); sys.exit(bad > 0)
