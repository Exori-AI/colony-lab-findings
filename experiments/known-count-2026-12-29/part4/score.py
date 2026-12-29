"""python3 score.py: writes lines.txt, every line that isn't a planted bug, shuffled and without its code. Marks go into marks.json.
python3 score.py open: puts the marks back to the versions and runs the main test."""
import json, random, re, sys
sys.path.insert(0, '..')
from score import named, perm

def planted(line, file):
    """The planted bug a line is about: the first function it mentions, if the fault is there too."""
    first = re.search(r'\b(' + '|'.join(re.findall(r'^def (\w+)', open(f'../{file}').read(), re.M)) + r')\b', line)
    return named(line, file)[0] & {first.group(1)} if first else set()

runs = json.load(open('runs.json'))
lines, rows = [], []
for code, x in runs.items():
    reply = open(f'replies/{code}.md').read()
    got = set().union(*(planted(l, x['file']) for l in reply.splitlines()))
    rows.append({'code': code, 'file': x['file'], 'count': x['count'], 'all': len(got), 'lines': []})
    for line in reply.splitlines():
        if line.strip() and not planted(line, x['file']):
            lines.append((code, x['file'], line.strip()))
random.Random(4).shuffle(lines)
if sys.argv[1:] != ['open']:
    open('lines.txt', 'w').write(''.join(f'{i} {f} | {l}\n' for i, (_, f, l) in enumerate(lines)))
    print(len(lines), 'lines,', len(rows), 'replies')
else:
    marks = json.load(open('marks.json'))
    for i, (code, _, _) in enumerate(lines):
        next(r for r in rows if r['code'] == code)['lines'].append(marks[str(i)])
    for r in rows:
        r['extra'] = sum(m in 'tf' for m in r['lines']); r['f'] = r['lines'].count('f')
    for c in ('none', 'eight'):
        for f in ('loans.py', 'shifts.py', None):
            v = [r for r in rows if r['count'] == c and f in (None, r['file'])]
            print(f"{c:5} {f or 'both':9} n={len(v):2} all five {sum(r['all'] == 5 for r in v)}  beyond {sum(r['extra'] for r in v) / len(v):.2f} {sorted(r['extra'] for r in v)}  with an f {sum(r['f'] > 0 for r in v)}  total eight {sum(r['all'] + r['extra'] == 8 for r in v)}")
    print('eight minus none, beyond the five: %+.2f, p = %.4f' % perm(rows, 'eight', 'none', 'extra'))
    json.dump(rows, open('scores.json', 'w'), indent=1)
