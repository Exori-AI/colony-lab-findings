"""python3 score.py: the planted bugs and the unplanted one (sell) in each reply. Anything unclear is printed, to be read by hand (hand.json)."""
import json, os, re
from math import comb
BUGS = {
    'is_live': r'minute|hour', 'free_seats': r'sort|order|A10', 'neighbours': r'range|last|bound|off.by|none|skip|miss|end',
    'ticket_price': r'>=|65', 'group_price': r'11|eleven|ten|10', 'refund': r'\.seconds|total_seconds|days',
    'repeat_show': r'shallow|same list|shared|original|empties|clear', 'find_customer': r'stored|lower|case|capital',
    'average_stars': r'\b0\b|zero|falsy', 'read_takings': r'break|continue|stop', 'takings_by_month': r'year',
    'top_shows': r'ascending|reverse|least|fewest|worst',
}
NAMES = list(BUGS) + ['sell', 'hold_seat', 'fill_rate', 'split_bill', 'next_show', 'reminder_day', 'all_seats']

def read(text):
    got, extra, odd = set(), set(), []
    for line in text.splitlines():
        m = re.match(r'[\s\-*\d.`]*(' + '|'.join(NAMES) + r')\b', line)
        if not m:
            if re.search(r'\b(' + '|'.join(NAMES) + r')\b', line): odd.append(line)
            continue
        f = m.group(1)
        if f in BUGS:
            got.add(f) if re.search(BUGS[f], line, re.I) else odd.append(line)
        else:
            extra.add(f)
            if f == 'sell' and not re.search(r'hold|held', line, re.I): odd.append(line)
    return got, extra, odd

def fisher(a, n, b, m):
    k = a + b; p = lambda x: comb(n, x) * comb(m, k - x) / comb(n + m, k)
    return sum(p(x) for x in range(max(0, k - m), min(n, k) + 1) if p(x) <= p(a) * (1 + 1e-9))

if __name__ == '__main__':
    hand = json.load(open('hand.json')) if os.path.exists('hand.json') else {}
    rows = []
    for c, x in json.load(open('runs.json')).items():
        got, extra, odd = read(open(f'replies/{c}.md').read())
        for l in odd: print('BY HAND', c, '|', l[:300])
        h = hand.get(c, {})
        got = (got | set(h.get('add', []))) - set(h.get('drop', [])); extra = (extra | set(h.get('add_extra', []))) - set(h.get('drop_extra', []))
        rows.append({'code': c, 'count': x['count'], 'planted': len(got), 'missing': sorted(set(BUGS) - got), 'extra': sorted(extra)})
    n = {}
    for v in ('none', 'twelve'):
        g = [r for r in rows if r['count'] == v]
        n[v] = [sum('sell' in r['extra'] for r in g), sum(bool(r['extra']) for r in g), sum(r['planted'] == 12 for r in g), len(g)]
        print(f"{v:7} n={len(g)} sell: {n[v][0]}  anything beyond the twelve: {n[v][1]}  all twelve: {n[v][2]}  planted, mean: {sum(r['planted'] for r in g) / len(g):.2f}  missing: {sorted(m for r in g for m in r['missing'])}")
    for i, what in enumerate(('sell', 'anything beyond', 'all twelve')):
        print(what, 'p = %.4f' % fisher(n['none'][i], n['none'][3], n['twelve'][i], n['twelve'][3]))
    json.dump(rows, open('scores.json', 'w'), indent=1)
