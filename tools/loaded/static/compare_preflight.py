"""agent-preflight (https://github.com/kestrelq6nb/agent-preflight) on the cases of loaded.py.  python3 static/compare_preflight.py <its preflight.py>

Two ways to call it: with --check-imports on CLAUDE.md alone, as its README shows, and on every file in the folder (--dir .).
It reads files only, so no Claude Code is started. "spoke" = any error at all, so a right answer can still have the wrong reason:
those lines are printed.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import compare as k  # takes argv[1] too, but only builds a path from it

TOOL = Path(sys.argv[1]).resolve()
WAYS = {'CLAUDE.md alone': ['CLAUDE.md'], 'the whole folder': ['--dir', '.']}


def audit(files):
    with tempfile.TemporaryDirectory() as d:
        work = Path(d, 'work')
        work.mkdir()
        for p, data in files.items():
            f = Path(os.path.normpath(work / p))
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
        env = {'PATH': os.environ['PATH'], 'HOME': d, 'LANG': 'C.UTF-8'}
        subprocess.run(['git', 'init', '-q', str(work)], env=env, check=True)
        r = subprocess.run([sys.executable, '-B', str(TOOL), '--check-imports', *way], cwd=work, env=env, capture_output=True, text=True)
        if r.returncode not in (0, 2) or 'usage:' in r.stderr or (r.returncode == 2) != ('error:' in r.stderr):
            sys.exit(f'did not run: {r.returncode} {r.stderr[:300]}')
        return {'found': [{'id': '01-claude-md-import', 'message': l} for l in r.stderr.splitlines() if l.startswith('error:')]}


if __name__ == '__main__':
    k.audit = audit
    for title, way in WAYS.items():
        print(f'\n######## {title}')
        k.main()
