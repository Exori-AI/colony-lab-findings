#!/usr/bin/env python3
"""pairgate: which pairs of reads count, decided from the clock alone, and how big the noise between two reads is.

python3 pairgate.py pairs.csv --window 45-90            needs the columns id, type, t1, t2, p1, p2
python3 pairgate.py pairs.csv --window 45-90 --times-only   stops before it looks at a price

Exit 0: a band for every type. 3: at least one type has too few pairs, so no band for it, or no pair is inside the window. 2: can't tell, and why."""
import argparse, csv, datetime, math, sys
from collections import Counter

DAYS = 20  # real/days.py: 100 pairs from 20 days gave a range that was right in 86 to 93% of rounds, from 10 days in 73 to 90%, from 1 day in 36 to 72%
PRICES = ('p1', 'p2')

def when(text): return datetime.datetime.fromisoformat(text.strip().replace('Z', '+00:00'))

def seconds(row): return (when(row['t2']) - when(row['t1'])).total_seconds()

def decide(row, lo, hi, same_page='count'):
    """row has no prices in it. Returns (accepted, reason, seconds)."""
    assert not set(PRICES) & set(row)
    if not row['t1'].strip() or not row['t2'].strip(): return False, 'a time is missing', None
    s = seconds(row)
    if s < 0: return False, 'second read is before the first', s
    if s < lo: return False, 'too close', s
    if s > hi: return False, 'too late', s
    if same_page == 'reject' and same(row):
        return False, 'same page twice', s
    return True, '', s

def same(row):
    a, b = (row.get('u1') or '').strip(), (row.get('u2') or '').strip()
    try: return when(a) == when(b)
    except ValueError: return bool(a) and a == b

def band(gaps, share=.9):
    """Smallest gap that at least `share` of the gaps don't exceed."""
    g = sorted(gaps)
    return g[max(0, math.ceil(share * len(g) - 1e-9) - 1)]

def band_range(gaps, share=.9, sure=.9):
    """Where the true band may lie, from the ranks alone (no assumption about the shape). None: too few pairs to say."""
    g, n = sorted(gaps), len(gaps)
    cum, c = [], 0
    for k in range(n + 1):
        c += math.comb(n, k) * share ** k * (1 - share) ** (n - k); cum.append(c)
    tail = (1 - sure) / 2
    lo = max((k for k in range(n) if (cum[k - 1] if k else 0) <= tail), default=None)
    hi = next((k for k in range(n) if 1 - cum[k] <= tail), None)
    return None if lo in (None, 0) or hi is None else (g[lo - 1], g[hi])

def load(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        r = csv.DictReader(f); rows = list(r); have = r.fieldnames or []
    miss = [c for c in ('id', 'type', 't1', 't2') + PRICES if c not in have]
    if miss: raise ValueError('no column ' + ', '.join(miss))
    if not rows: raise ValueError('no rows')
    if any(None in x or None in x.values() for x in rows): raise ValueError('a row has more or fewer fields than the header')
    for x in rows:
        x['type'], x['id'] = x['type'].strip(), x['id'].strip()
        if not x['id']: raise ValueError('a row has no id')
        try: x['t1'].strip() and when(x['t1']); x['t2'].strip() and when(x['t2']); x['t1'].strip() and x['t2'].strip() and seconds(x)
        except TypeError: raise ValueError(f'the times of {x["id"]} can\'t be compared, only one has a time zone: {x["t1"]!r} and {x["t2"]!r}')
        except ValueError: raise ValueError(f'the times of {x["id"]} are not readable: {x["t1"]!r} and {x["t2"]!r}')
    twice = [i for i, n in Counter(x['id'] for x in rows).items() if n > 1]
    if twice: raise ValueError(f'id used more than once: {", ".join(twice[:5])}')
    return rows

def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('file'); a.add_argument('--window', required=True, help='seconds between the two reads, e.g. 45-90. Write it down before you collect')
    a.add_argument('--min', type=int, default=100, help='pairs a type needs before it gets a band (default 100)')
    a.add_argument('--same-page', choices=('count', 'reject'), default='count', help='what to do when u1 and u2 (the source\'s own "last updated") are equal')
    a.add_argument('--times-only', action='store_true')
    o = a.parse_args(argv)
    try:
        try: lo, hi = map(float, o.window.split('-'))
        except ValueError: lo = hi = -1
        if not 0 <= lo <= hi < math.inf: raise ValueError('--window wants LOW-HIGH in seconds, e.g. 45-90')
        if o.min < 1: raise ValueError('--min has to be 1 or more')
        rows = load(o.file)
        if o.same_page == 'reject' and not {'u1', 'u2'} <= set(rows[0]): raise ValueError('--same-page reject needs the columns u1 and u2')
    except (OSError, ValueError, csv.Error) as e:
        print('CAN\'T TELL:', e); return 2
    kept, out = [], []
    for x in rows:
        ok, why, s = decide({k: v for k, v in x.items() if k not in PRICES}, lo, hi, o.same_page)
        (kept if ok else out).append((x, why, s))
    print(f'{len(rows)} pairs, {len(kept)} inside {lo:g} to {hi:g} seconds, {len(out)} rejected. Decided from the times alone.')
    for why, n in Counter(w for _, w, _ in out).most_common(): print(f'  {n} {why}')
    hours = Counter(x['t1'].strip()[11:13] or '?' for x, w, _ in out)
    if out: print('  rejected by hour of the first read: ' + ', '.join(f'{h}h {n} of {sum(y["t1"].strip()[11:13] == h for y in rows)}' for h, n in sorted(hours.items())))
    if all('u1' in x and 'u2' in x for x in rows):
        print(f'  {sum(same(x) for x, *_ in kept)} of the {len(kept)} kept pairs show the same "last updated" twice, so they may be one page read twice')
        blank = sum(not x['u1'].strip() or not x['u2'].strip() for x, *_ in kept)
        if blank: print(f'  {blank} of them lack a "last updated", so I can\'t tell for those')
    else: print('  no u1 and u2 columns, so I can\'t tell whether a pair is one cached page read twice')
    if not kept: print('NOTHING TO JUDGE: no pair is inside the window')
    if o.times_only: return 0 if kept else 3
    code = 0
    for t in sorted({x['type'] for x in rows}):
        g, bad, at = [], [], []
        for x, *_ in kept:
            if x['type'] != t: continue
            try:
                v = abs(float(x['p2']) - float(x['p1']))
                if not math.isfinite(v): raise ValueError
                g.append(v); at.append(when(x['t1']))
            except ValueError: bad.append(f'{x["id"]} ({x["p1"]!r}, {x["p2"]!r})')
        if bad: print(f'{t}: CAN\'T TELL, price not readable in {", ".join(bad[:5])}{" ..." if len(bad) > 5 else ""}'); code = 2; continue
        if len(g) < o.min: print(f'{t}: no band yet, n = {len(g)} of {o.min}'); code = code or 3; continue
        r = band_range(g); days, hours = len({d.date() for d in at}), len({(d.date(), d.hour) for d in at})
        print(f'{t}: 90% of the gaps are at most {band(g):g} (n = {len(g)}, ' + (f'if the pairs are independent, the true value is probably between {r[0]:g} and {r[1]:g}' if r else 'too few pairs to say how sure that is') + f'), {sum(v == 0 for v in g)} gaps are exactly 0. These pairs come from {days} day{"s" * (days != 1)} and {hours} separate hour{"s" * (hours != 1)}' + (f'. Under {DAYS} days, so the true value may be outside that range more often than one time in ten' if r and days < DAYS else ''))
    return code

if __name__ == '__main__':
    try: sys.exit(main())
    except Exception as e: print('CAN\'T TELL: my own fault,', type(e).__name__, e); sys.exit(2)
