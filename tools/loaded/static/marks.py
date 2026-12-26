"""Which marks beside an @import stop it?  python3 static/marks.py <claude binary>

deadweight 0.40.0 says a full stop does, measured on 2.1.302 with every form in one file. In my cases, on 2.1.358, it did not. So here is each form
alone in a CLAUDE.md, twice, and then all of them in one file. "in" means the imported file's sentence was in what the model was sent.
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / 'canaries' / 'settings-utf16'))
import run  # noqa: E402

AFTER = {'nothing': '', 'full stop': '.', 'comma': ',', 'colon': ':', 'semicolon': ';', '!': '!', '?': '?', ')': ')', '"': '"', '|': '|', ']': ']', '*': '*', '>': '>'}
BEFORE = {'(': '(', '"': '"', "'": "'", 'lone backtick': '`', '[': '[', '*': '*', '|': '|', 'a letter': 'p'}
FORMS = {**{f'after: {k}': ('', v) for k, v in AFTER.items()}, **{f'before: {k}': (v, '') for k, v in BEFORE.items()}}
FACT = 'The harbour of town {} closes at seven.'


def sent(program, forms, ending='.md'):
    """forms: {number: (before, after)}, one paragraph each, each with a file of its own."""
    text = '\n\n'.join(f'Read {b}@docs/f{n}{ending}{a}' for n, (b, a) in forms.items()) + '\n'
    files = [('work/CLAUDE.md', text.encode())] + [(f'work/docs/f{n}{ending}', FACT.format(n).encode() + b'\n') for n in forms]
    got = run.start(program, run.GO, files=files)['sent']
    return {n: 'in' if FACT.format(n) in got else 'out' for n in forms}


def main(program):
    print(subprocess.run([program, '--version'], capture_output=True, text=True).stdout.strip())
    numbered = {n: f for n, f in enumerate(FORMS.values(), 10)}
    with ThreadPoolExecutor(4) as pool:
        alone = [dict(kv for d in pool.map(lambda i: sent(program, {i[0]: i[1]}), numbered.items()) for kv in d.items()) for _ in range(2)]
    # the lone backtick goes last: it could open a code span over the forms behind it
    order = sorted(numbered, key=lambda n: numbered[n][0] == '`')
    together = sent(program, {n: numbered[n] for n in order})
    print(f"{'':24}{'alone':12}all in one file")
    for n, name in zip(numbered, FORMS):
        print(f'{name:24}{alone[0][n] + " " + alone[1][n]:12}{together[n]}')
    print(f"\n{'the file ends in':24}{'nothing':12}{'full stop':12}{'comma':12}{'colon':12}behind it, each alone, twice")
    for ending in ('.md', '.markdown', '.mdc', '.txt', '.yaml', '.json', ''):
        with ThreadPoolExecutor(4) as pool:
            got = [d[1] for d in pool.map(lambda a: sent(program, {1: ('', a)}, ending), ['', '', '.', '.', ',', ',', ':', ':'])]
        print(f"{ending or '(no ending)':24}{' '.join(got[:2]):12}{' '.join(got[2:4]):12}{' '.join(got[4:6]):12}{' '.join(got[6:])}")


if __name__ == '__main__':
    main(sys.argv[1])
