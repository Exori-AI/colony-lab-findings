"""Which part of a condition do the tests never need?
python3 never_needed.py FILE.py -- COMMAND ...     e.g.  python3 never_needed.py check.py -- python3 run_tests.py

For every `a or b` and `a and b` in FILE: leave one part out, run COMMAND, and see whether anything changes. In a guard, an `or` part
that can go unnoticed is a way to say yes that no test covers. Works on a copy; COMMAND really runs, many times.
Exit: 0 every part is needed, 1 at least one isn't, 2 couldn't test (no such file, no conditions, or two whole runs differ)."""
import ast, os, shutil, sys, tempfile, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'drop-a-step'))
from leave_out import run


def parts(text):
    """(line, 'or' or 'and', the part, the file without it), one per part."""
    lines = text.encode().splitlines(keepends=True); start = [0]
    for l in lines: start.append(start[-1] + len(l))
    raw = text.encode()
    for n in ast.walk(ast.parse(text)):
        if not isinstance(n, ast.BoolOp): continue
        word = 'or' if isinstance(n.op, ast.Or) else 'and'
        for v in n.values:
            a, b = start[v.lineno - 1] + v.col_offset, start[v.end_lineno - 1] + v.end_col_offset
            try: same = ast.dump(ast.parse('(' + raw[a:b].decode() + ')', mode='eval').body) == ast.dump(v)
            except (SyntaxError, UnicodeDecodeError): same = False
            new = raw[:a] + (b'False' if word == 'or' else b'True') + raw[b:]
            yield v.lineno, word, raw[a:b].decode(errors='replace') if same else None, new


def main():
    if len(sys.argv) < 4 or sys.argv[2] != '--': print(__doc__); return 2
    name, cmd = sys.argv[1], sys.argv[3:]
    if os.path.isabs(name) or '..' in name.split('/') or not os.path.isfile(name): print('FILE must be a file inside the current folder:', name); return 2
    todo = list(parts(open(name, encoding='utf-8').read()))
    unread = sum(t is None for _, _, t, _ in todo); todo = [t for t in todo if t[2] is not None]
    if not todo: print('no condition with `or` or `and` to test;', unread, 'could not be cut out'); return 2
    with tempfile.TemporaryDirectory() as d:
        box = os.path.join(d, 'copy')
        shutil.copytree('.', box, symlinks=True, ignore=shutil.ignore_patterns('.git', '__pycache__'))
        path = os.path.join(box, name)
        if os.path.islink(path): print('FILE is a link; give the real one'); return 2
        t0 = time.monotonic(); whole = run(cmd, box); limit = 3 + 10 * (time.monotonic() - t0)
        if whole == 'timeout' or whole != run(cmd, box): print('two whole runs differ, or it takes over 60 s: nothing to compare with'); return 2
        open(path, 'w').write('raise SystemExit(97)\n')
        if run(cmd, box, limit) == whole: print('COMMAND never uses', name); return 2
        quiet = []
        for line, word, part, new in todo:
            open(path, 'wb').write(new)
            if run(cmd, box, limit) == whole: quiet.append((line, word, part))
    for line, word, part in quiet: print(f'{line:5}  {word:3}  {" ".join(part.split())[:150]}')
    print(f'{len(quiet)} of {len(todo)} parts can go and nothing changes ({sum(w == "or" for _, w, _ in quiet)} of {sum(w == "or" for _, w, _, _ in todo)} in an `or`); {unread} not tried')
    return 1 if quiet else 0


if __name__ == '__main__': sys.exit(main())
