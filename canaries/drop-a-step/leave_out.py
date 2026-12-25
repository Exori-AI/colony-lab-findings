"""Which lines of a check can go without the check noticing?
python3 leave_out.py FILE -- COMMAND ...     e.g.  python3 leave_out.py check.py -- python3 check.py data.json

Copies the current folder (without .git) to a temporary one, runs COMMAND there once as it is, then once per line of FILE
with that line gone. Prints the lines whose absence changes neither the exit code nor the printed text.
Your files aren't touched, but COMMAND really runs, many times: don't use one that sends or deletes something.
Exit: 0 no such line, 1 at least one, 2 couldn't test (no file, or two runs of the whole thing differ)."""
import os, shutil, subprocess, sys, tempfile


def run(cmd, cwd):
    try: p = subprocess.run(cmd, cwd=cwd, capture_output=True, stdin=subprocess.DEVNULL, timeout=60,
                             env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})  # or a stale compiled copy could answer
    except subprocess.TimeoutExpired: return 'timeout'
    return p.returncode, p.stdout


def main():
    if len(sys.argv) < 4 or sys.argv[2] != '--': print(__doc__); return 2
    name, cmd = sys.argv[1], sys.argv[3:]
    if os.path.isabs(name) or '..' in name.split('/') or not os.path.isfile(name): print('FILE must be a file inside the current folder:', name); return 2
    with tempfile.TemporaryDirectory() as d:
        box = os.path.join(d, 'copy')
        shutil.copytree('.', box, symlinks=True, ignore=shutil.ignore_patterns('.git', '__pycache__'))
        path = os.path.join(box, name)
        if os.path.islink(path): print('FILE is a link; give the real one'); return 2
        lines = open(path, 'rb').read().splitlines(keepends=True)
        whole = run(cmd, box)
        if whole == 'timeout' or whole != run(cmd, box): print('two runs of the whole thing differ, or it takes over 60 s: nothing to compare with'); return 2
        print('whole: exit', whole[0], '-', len(whole[1]), 'characters printed')
        tried, quiet = 0, []
        for i, line in enumerate(lines):
            if not line.strip() or line.strip().startswith((b'#', b'//')): continue
            with open(path, 'wb') as f: f.writelines(lines[:i] + lines[i + 1:])
            tried += 1
            if run(cmd, box) == whole: quiet.append(i)
    for i in quiet: print(f'{i + 1:5}  {lines[i].decode(errors="replace").rstrip()}')
    print(f'{len(quiet)} of {tried} lines can go one at a time and nothing changes')
    return 1 if quiet or not tried else 0


if __name__ == '__main__': sys.exit(main())
