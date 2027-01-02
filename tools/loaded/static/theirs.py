"""loaded.py on the import spellings deadweight measured.  python3 static/theirs.py <deadweight clone, v0.42.0>

Their tests/test_import_markup.py lists spellings of an import and whether the file loaded on Claude Code 2.1.358, each run twice.
The labels are theirs, not mine. No Claude Code is started: "loaded" is put into the hook's record when their label says so.
Three questions:
  gone     the file would load, but isn't there: does the hook name it?
  loads    the file is there and loads: is the hook silent?
  stopped  the file is there and doesn't load: does the hook name it?
"gone" and "stopped" are also counted without the spellings that have a backtick, a ~~~ fence, a comment or :// in them: there the
writer may have meant no import, and silence can be right. Exit 0 if every answer to those is yes, 1 if not, 2 if their list isn't there.
"""
import os
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
if not Path(*sys.argv[1:2], 'tests', 'test_import_markup.py').is_file():
    print('no tests/test_import_markup.py in the folder you named')
    sys.exit(2)
sys.path[:0] = [str(HERE.parent), str(Path(sys.argv[1]) / 'tests')]
import loaded  # noqa: E402
import test_import_markup as theirs  # noqa: E402

NAME = 'docs/shop-x.md'
APART = re.compile(r'`|~~~|<!--|://')


def names(form, present, loads):
    """Does the hook say that the imported file was not loaded?"""
    with tempfile.TemporaryDirectory() as d:
        d = os.path.realpath(d)
        top, target = Path(d, 'CLAUDE.md'), Path(d, NAME)
        target.parent.mkdir()
        top.write_text('# shop-api\n\n' + form.replace('P', '@' + NAME))
        if present:
            target.write_text('The harbour closes at seven.\n')
        seen = {str(top): 'session_start', **({str(target): 'include'} if present and loads else {})}
        said = [b for row in loaded.look(seen) for b in row[5]]
        return any(f'@{NAME}, and it was not loaded' in b for b in said), said


def main():
    forms, status = theirs.FORMS, 0
    for title, label, present, want in (('gone', True, False, True), ('loads', True, True, False), ('stopped', False, True, True)):
        some, wrong = [f for f, ok in forms if ok == label], []
        for f in some:
            named, said = names(f, present, label)
            if named != want or (not want and said):
                wrong.append((f, said))
        clear, missed = [f for f in some if not APART.search(f)], [f for f, _ in wrong if not APART.search(f)]
        print(f'{title}: {len(some) - len(wrong)} of {len(some)}, without code, comments and URLs {len(clear) - len(missed)} of {len(clear)}')
        if '--list' in sys.argv:
            for f, said in wrong:
                print('   ', repr(f)[:150], '|', '; '.join(s.split('CLAUDE.md ', 1)[-1] for s in said)[:150] or 'silent')
        status |= bool(missed)
    return status


if __name__ == '__main__':
    sys.exit(main())
