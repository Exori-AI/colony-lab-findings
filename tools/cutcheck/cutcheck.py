#!/usr/bin/env python3
"""cutcheck.py BEFORE AFTER [--key FIELD]... [--skip-repeated] [--ok FIELD]...

An agent cleaned your dataset. What was in it before and isn't in it now?
Compares two .jsonl, .json (a list), .csv or .tsv files row by row, field by field, and prints counts, never contents.

exit 0   nothing gone, nothing changed
     20  something from BEFORE is not in AFTER: a row, a field, or words inside a field
     21  everything is still there, but something was added or moved
     22  can't compare: unreadable, no rows, the key is missing or repeated, or rows were skipped and the rest is fine
     2   usage
"""
import argparse, csv, json, os, sys
from collections import Counter

class Cannot(Exception):
    pass

def flat(v, path=''):
    """One row as {field path: text}. Empty lists and objects count as empty text."""
    if isinstance(v, dict) and v:
        out = {}
        for k, x in v.items():
            out.update(flat(x, f'{path}.{k}' if path else str(k)))
        return out
    if isinstance(v, list) and v:
        out = {}
        for i, x in enumerate(v):
            out.update(flat(x, f'{path}[{i}]'))
        return out
    if v is None or v == [] or v == {}:
        v = ''
    return {path or 'row': v if isinstance(v, str) else json.dumps(v)}

def load(name):
    kind = os.path.splitext(name)[1].lower()
    try:
        with open(name, encoding='utf-8-sig', newline='') as f:
            if kind == '.jsonl':
                rows = []
                for n, line in enumerate(f, 1):
                    if line.strip():
                        try:
                            rows.append(json.loads(line))
                        except ValueError:
                            raise Cannot(f'{name}: line {n} is not JSON')
            elif kind == '.json':
                rows = json.load(f)
                if not isinstance(rows, list):
                    raise Cannot(f'{name}: not a list of rows')
            elif kind in ('.csv', '.tsv'):
                csv.field_size_limit(2**31 - 1)      # the most Windows takes
                r = csv.reader(f, delimiter='\t' if kind == '.tsv' else ',')
                head = next(r, None)
                if not head:
                    raise Cannot(f'{name}: no header')
                if len(set(head)) != len(head):
                    raise Cannot(f'{name}: two columns have the same name')
                rows = []
                for x in r:
                    if not x:
                        continue
                    if len(x) != len(head):
                        raise Cannot(f'{name}: line {r.line_num} has {len(x)} fields, the header has {len(head)}')
                    rows.append(dict(zip(head, x)))
            else:
                raise Cannot(f'{name}: I read .jsonl, .json, .csv and .tsv')
    except (OSError, ValueError, csv.Error, RecursionError) as e:
        raise Cannot(f'{name}: {e}')
    if not rows:
        raise Cannot(f'{name}: no rows')
    return [flat(x) for x in rows]

def by_key(rows, key, name, skip):
    """-> {key values: row}, {key values that are repeated: how many rows}"""
    out, again = {}, Counter()
    for n, r in enumerate(rows, 1):
        k = tuple(r.get(f, '') for f in key)
        if not any(x.strip() for x in k):
            raise Cannot(f'{name}: row {n} has no {" + ".join(key)}')
        if k in out:
            if not skip:
                raise Cannot(f'{name}: {" + ".join(key)} is repeated, first at row {n} (add another --key, or --skip-repeated)')
            again[k] += 1
        out[k] = r
    return out, {k: n + 1 for k, n in again.items()}

def label(k):
    s = ' + '.join(' '.join(x.split()) for x in k)
    return s if len(s) <= 60 else s[:57] + '...'

def pair(a, b, key, names, skip=False):
    """-> (pairs, rows gone, rows new, how, rows skipped). A pair is (label, before, after)."""
    if key:
        (A, twiceA), (B, twiceB) = by_key(a, key, names[0], skip), by_key(b, key, names[1], skip)
        out = set(twiceA) | set(twiceB)
        skipped = sum(twiceA.get(k, k in A) for k in out), sum(twiceB.get(k, k in B) for k in out)
        A, B = ({k: r for k, r in X.items() if k not in out} for X in (A, B))
        return ([(label(k), A[k], B[k]) for k in A if k in B], [label(k) for k in A if k not in B],
                [label(k) for k in B if k not in A], 'by ' + ' + '.join(key), skipped if out else None)
    left = Counter(json.dumps(r, sort_keys=True) for r in b)
    resta = []
    for n, r in enumerate(a, 1):
        s = json.dumps(r, sort_keys=True)
        if left[s]:
            left[s] -= 1
        else:
            resta.append((f'row {n}', r))
    restb = []
    for r in reversed(b):                       # the last copies are the spare ones
        s = json.dumps(r, sort_keys=True)
        if left[s]:
            left[s] -= 1
            restb.append(r)
    restb.reverse()
    if not resta and not restb:
        return [], [], [], 'whole rows', None
    if len(resta) == len(restb):
        return [(n, r, s) for (n, r), s in zip(resta, restb)], [], [], 'whole rows, the rest in order (a guess: give --key if you can)', None
    return [], [n for n, _ in resta], [f'new {i}' for i in range(1, len(restb) + 1)], 'whole rows only: a changed row counts as one gone and one new (give --key)', None

def words_gone(x, y):
    return sum(len(w) * n for w, n in (Counter(x.split()) - Counter(y.split())).items())

def compare(pairs):
    """-> {field: Counter of what happened}, {field: characters gone}, {field: first labels}"""
    what, chars, where = {}, Counter(), {}
    for label, x, y in pairs:
        for f in list(x) + [f for f in y if f not in x]:
            old, new = x.get(f, ''), y.get(f)
            if old == new:
                continue
            gone = words_gone(old, new or '')
            if new is None and not old.strip() and any(g.startswith((f + '.', f + '[')) for g in y):
                kind = 'only added or moved'    # an empty list or object that got something in it
            elif new is None:
                kind = 'field gone' if old.strip() else 'empty field gone'
            elif gone:
                kind = 'emptied' if not new.strip() else 'text gone'
            else:
                kind = 'only added or moved'
            what.setdefault(f, Counter())[kind] += 1
            chars[f] += gone
            if gone or kind == 'empty field gone':
                where.setdefault(f, []).append(label)
    return what, chars, where

def main(argv=None):
    p = argparse.ArgumentParser(usage='cutcheck.py BEFORE AFTER [--key FIELD]... [--skip-repeated] [--ok FIELD]...')
    p.add_argument('before'); p.add_argument('after')
    p.add_argument('--key', action='append', default=[], help='the field that names a row, for example id; repeat it if it takes two')
    p.add_argument('--skip-repeated', action='store_true', help='leave out rows whose key is not unique, and say how many')
    p.add_argument('--ok', action='append', default=[], help='a field that was meant to change; still printed')
    o = p.parse_args(argv)
    if o.skip_repeated and not o.key:
        p.error('--skip-repeated needs --key')
    try:
        a, b = load(o.before), load(o.after)
        pairs, gone, new, how, skipped = pair(a, b, o.key, (o.before, o.after), o.skip_repeated)
    except Cannot as e:
        print(f"CAN'T COMPARE  {e}")
        return 22
    what, chars, where = compare(pairs)
    print(f'rows: {len(a)} before, {len(b)} after, matched {how}')
    if skipped:
        print(f'rows NOT compared, their key is repeated: {skipped[0]} before, {skipped[1]} after')
    if gone:
        print(f'rows gone: {len(gone)}, first: {", ".join(gone[:3])}')
    if new:
        print(f'rows new: {len(new)}')
    lost = bool(gone)
    for f in sorted(what, key=lambda f: -chars[f]):
        ok = f in o.ok
        lost = lost or (f in where and not ok)
        line = f'{f}: ' + ', '.join(f'{k} in {n}' for k, n in what[f].items())
        if chars[f]:
            line += f'; {chars[f]} characters, first: {", ".join(where[f][:3])}'
        print(line + (' (you said ok)' if ok else ''))
    if lost:
        print('GONE  something from before is not there now')
        return 20
    if skipped:
        print("CAN'T COMPARE all of it: nothing is gone from the rows I could pair")
        return 22
    if new or any(f not in o.ok for f in what):
        print('CHANGED  nothing is gone, something was added or moved')
        return 21
    print('SAME' if not what else 'SAME, apart from the fields you said ok')
    return 0

if __name__ == '__main__':
    sys.exit(main())
