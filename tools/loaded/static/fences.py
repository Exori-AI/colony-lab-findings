"""Does the hook name a file that came in out of a code block?  python3 static/fences.py <deadweight clone, v0.42.0> <claude binary>

deadweight's 58 spellings with a code fence in a > quote, once each. A row is right if the hook names the file exactly when it arrived out of
the block, and never as lost when it was only in the block. MEANT are the spellings where the path stands outside the block (by hand, before the first run).
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(Path(sys.argv[1]) / 'tests')]
import test_import_markup as theirs  # noqa: E402
import try_cases as c  # noqa: E402

FORMS = [f for f, _ in theirs.FORMS if re.search(r'^> *(```|~~~)', f, re.M)]
MEANT = [f for f in FORMS if '```sh\n> make\n> ```\n> P' in f or f.endswith(('> x\n> ```\n> P', '> x\n> ```\n\nP', '> x\n\nP')) or f == '- a\n</div>\n> - P\n> ~~~']


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True).stdout.strip(), flush=True)
    right = 0
    for form in FORMS:
        text = '# shop-api\n\n' + form.replace('P', '@docs/shop-x.md') + '\n'
        files = {'CLAUDE.md': text.encode(), 'docs/shop-x.md': c.F, 'docs/b.md': b'hello\n'}
        sent, said = c.go(program, files)
        came, named, lost = c.FACT in sent, 'only names @docs/shop-x.md' in said, 'imports @docs/shop-x.md, and it was not' in said
        ok = (not named and lost == (not came)) if form in MEANT else (named == came and not lost)
        right += ok
        print(f"{'right' if ok else 'WRONG':6}{'loads' if came else 'does not':10}{'named' if named else 'lost' if lost else 'silent':8}{'meant' if form in MEANT else 'in the block':14}{form!r}", flush=True)
    print(f'{right} of {len(FORMS)} right')
    return right != len(FORMS)


if __name__ == '__main__':
    sys.exit(main(sys.argv[2]))
