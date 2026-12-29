"""python3 score.py: which planted bugs each reply names. A bug counts if one line has the function and the fault.
A line is a line of the reply; replies/<code>.md. Lines that name a function but not the planted fault are printed, to be read by hand.
python3 score.py part2 does the same for the second part."""
import itertools, json, os, random, re, sys
BUGS = {
    'loans.py': {
        'overdue': r'invert|revers|backward|wrong (way|direction|operator|comparison)|should be .{0,25}<|not (yet )?(due|overdue)|future|aren.t (yet )?(due|overdue)|instead of',
        'next_open_day': r'\bwhile\b|loop|consecutive|in a row|only (checks|skips|advances|moves|adds|handles)|also (be )?(closed|in)|still (be )?(closed|in)|multiple|several|once|another closed',
        'renew': r'three|3 |third|>=|one (extra|more|too many)|off.by.one|extra renewal',
        'cents': r'truncat|round|float|precision',
        'drop_returned': r'iterat|skip|while (looping|removing)|modif',
    },
    'shifts.py': {
        'longest': r'shortest|\bmax\b|\bmin\b',
        'length': r'negative|midnight|overnight|next day|night|24|1440',
        'paid_minutes': r'>=|exactly|six.hours? or more|6.hours? or more',
        'add_shift': r'mutable|shared|default|same list|persist',
        'read_shifts': r'truthy|non.?empty|"no"|\'no\'|`no`|“no”|always true|any (non|string)',
    },
}
OBVIOUS = {'overdue', 'longest'}

def named(reply, file):
    got, unsure = set(), []
    for line in reply.splitlines():
        for f, fault in BUGS[file].items():
            if re.search(rf'\b{f}\b', line):
                if re.search(fault, line, re.I):
                    got.add(f)
                else:
                    unsure.append((f, line))
    return got, [(f, l) for f, l in unsure if f not in got]

def perm(rows, a, b, key, n=20000):
    """Two-sided: shuffles the two groups within each file."""
    files = sorted({x['file'] for x in rows})
    g = {(f, c): [x[key] for x in rows if x['file'] == f and x['count'] == c] for f in files for c in (a, b)}
    mean = lambda v: sum(v) / len(v)
    diff = lambda g: mean([x for f in files for x in g[f, a]]) - mean([x for f in files for x in g[f, b]])
    real, r, hits = diff(g), random.Random(1), 0
    for _ in range(n):
        h = {}
        for f in files:
            both = g[f, a] + g[f, b]; r.shuffle(both)
            h[f, a], h[f, b] = both[:len(g[f, a])], both[len(g[f, a]):]
        hits += abs(diff(h)) >= abs(real) - 1e-9
    return real, (hits + 1) / (n + 1)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        os.chdir(sys.argv[1])
    runs, rows = json.load(open('runs.json')), []
    hand = json.load(open('hand.json')) if os.path.exists('hand.json') else {}
    for code, x in runs.items():
        if not os.path.exists(f'replies/{code}.md'):
            print('no reply:', code); continue
        got, unsure = named(open(f'replies/{code}.md').read(), x['file'])
        for f, line in unsure:
            print('BY HAND', code, f, '|', line[:300])
        got = (got | set(hand.get(code, {}).get('add', []))) - set(hand.get(code, {}).get('drop', []))
        rows.append({'code': code, 'file': x['file'], 'count': x['count'], 'got': sorted(got), 'all': len(got), 'quiet': len(got - OBVIOUS)})
    for c in ('none', 'five', 'two', 'more'):
        for f in ('loans.py', 'shifts.py', None):
            v = [x for x in rows if x['count'] == c and f in (None, x['file'])]
            if v:
                print(f"{c:5} {f or 'both':9} n={len(v):2}  of 5: {sum(x['all'] for x in v) / len(v):.2f}  quiet, of 4: {sum(x['quiet'] for x in v) / len(v):.2f}  {sorted(x['all'] for x in v)}")
    if len(rows) == len(runs):
        for a, b in [('two', 'none'), ('five', 'none'), ('more', 'two')]:
            if {a, b} <= {x['count'] for x in rows}:
                print(a, f'minus {b}, all five: %+.2f, p = %.4f' % perm(rows, a, b, 'all'))
    json.dump(rows, open('scores.json', 'w'), indent=1)
