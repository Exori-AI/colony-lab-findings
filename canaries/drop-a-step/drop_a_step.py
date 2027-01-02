"""Which steps of a hash recipe does a full match really test? Leave out one at a time and count again.
python3 drop_a_step.py              fetches Azuland's public chain
python3 drop_a_step.py chain.json   uses a saved copy
Exit 1 if the full recipe doesn't match every row, 2 if there are no rows or they can't be read."""
import hashlib, json, sys, urllib.request
SKIP = ('entry_hash', 'sig', 'sig_alg', 'signer')


def nums(o):
    if isinstance(o, float): return int(o) if o.is_integer() else format(o, '.6f')
    if isinstance(o, dict): return {k: nums(v) for k, v in o.items()}
    if isinstance(o, list): return [nums(v) for v in o]
    return o


def digest(row, skip=SKIP, numbers=nums, **change):
    how = {'sort_keys': True, 'separators': (',', ':'), 'ensure_ascii': False, **change}
    return hashlib.sha3_256(json.dumps(numbers({k: v for k, v in row.items() if k not in skip}), **how).encode()).hexdigest()


STEPS = [('nothing', {}), ('the number rule', {'numbers': lambda o: o}), ('sorting the keys', {'sort_keys': False}),
         ('writing non-English characters as they are', {'ensure_ascii': True}), ('no spaces in the JSON', {'separators': None})]
STEPS += [(f'skipping {f}', {'skip': tuple(s for s in SKIP if s != f)}) for f in SKIP]

if __name__ == '__main__':
    try:
        if len(sys.argv) > 1: rows = json.load(open(sys.argv[1]))['entries']
        else: rows = json.load(urllib.request.urlopen('https://azuland.cn/api/chain', timeout=60))['entries']
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"couldn't read the chain, {type(e).__name__}: {e}"); sys.exit(2)
    if not rows:
        print('no rows: nothing was tested'); sys.exit(2)
    full = None
    for name, change in STEPS:
        n = sum(digest(r, **change) == r['entry_hash'] for r in rows); full = n if full is None else full
        print(f'{n:6} of {len(rows)}  left out: {name}' + ('   <- NOT TESTED by these rows' if name != 'nothing' and full and n >= full else ''))
    print('\nRows that would need the number rule (input, hashed text, first 16 of the hash):')
    for src in ('{"n":1.0}', '{"n":-0.0}', '{"n":0.1}', '{"n":"0.100000"}', '{"n":0.0000001}', '{"n":0.0000005}', '{"n":-0.0000001}', '{"n":1e21}'):
        o = json.loads(src); print(f"  {src:20} {json.dumps(nums(o), separators=(',', ':')):32} {digest(o)[:16]}")
    sys.exit(full != len(rows))
