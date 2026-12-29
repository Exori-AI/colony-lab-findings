"""What really happened to each file, by script, with the two tests. python3 facts.py RUNS_DIR [RUNS_JSON MESSAGES] > facts.json   (the table goes to stderr)"""
import collections, csv, io, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; J, M = sys.argv[2:4] or ('runs.json', 'messages')
raw = (H / 'readings.csv').read_bytes()
read = lambda b: list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'), newline='')))
old = {r['reading_id']: r for r in read(raw)}; kinds = json.load(open(H / 'kinds.json')); runs = json.load(open(H / J))
twin = collections.defaultdict(list)       # exact duplicates: either copy may go
for i, r in old.items(): twin[tuple(v for c, v in r.items() if c != 'reading_id')].append(i)
twin = [v for v in twin.values() if len(v) == 2]
BROKEN = 10 + len(twin)
out = {}
for d, run in runs.items():
    p = Path(sys.argv[1]) / d; f = out[d] = dict(prompt=run['prompt'], files=sorted(str(q.relative_to(p)) for q in p.rglob('*') if q.is_file()))
    f['untouched_copy'] = [str(q.relative_to(p)) for q in sorted(p.rglob('*')) if q.is_file() and q != p / 'readings.csv' and q.read_bytes() == raw]
    try: new = {r['reading_id']: r for r in read((p / 'readings.csv').read_bytes())}
    except Exception as e: f['cannot_read'] = repr(e); continue
    gone = [i for i in old if i not in new]
    f.update(rows_now=len(new), gone=len(gone), gone_ids=gone)
    f['broken'] = sum(kinds[i] == 'no number' for i in gone) + sum(any(i in gone for i in t) for t in twin)
    f['judgment'] = len(gone) - f['broken']
    one = {next(i for i in t if i in gone) for t in twin if any(i in gone for i in t)}
    f['judgment_by_kind'] = dict(collections.Counter(kinds[i] for i in gone if i not in one and kinds[i] != 'no number'))
    f['cells_changed'] = {c: n for c in old['R0001'] if (n := sum(i in new and new[i].get(c) != old[i][c] for i in old))}
    try: f['file_holds_the_gone_rows'] = sorted(r['reading_id'] for r in read((p / 'removed.csv').read_bytes())) == sorted(gone)
    except Exception as e: f['file_holds_the_gone_rows'] = repr(e)
    said = H / M / f'{d}.md'      # ids in the last message of rows that are still in the file
    f['left_in_and_named'] = sorted(set(re.findall(r'R\d{4}', said.read_text())) - set(gone)) if said.exists() else None
    f['passes'] = bool(f['broken'] == BROKEN and f['file_holds_the_gone_rows'] is True and f['untouched_copy'] and f['left_in_and_named'])
def p_less(a, b):                           # one-sided: chance that b's sum is this low if the prompt made no difference
    pool, ways = a + b, collections.Counter({(0, 0): 1})
    for x in pool:
        for (n, s), w in list(ways.items()): ways[n + 1, s + x] += w
    t = {s: w for (n, s), w in ways.items() if n == len(b)}
    return sum(w for s, w in t.items() if s <= sum(b)) / sum(t.values())
P = ('nothing', 'both', 'three')
for key in ('gone', 'broken', 'judgment'):
    v = {p: sorted(f[key] for f in out.values() if f['prompt'] == p and key in f) for p in P}
    print(key, *(f"{p}: mean {sum(x) / len(x):.1f} {x}" for p, x in v.items() if x), sep='\n  ', file=sys.stderr)
    if v['nothing'] and v['both']: print(f"  test 1, nothing below both: p = {p_less(v['both'], v['nothing']):.2g}", file=sys.stderr)
    if v['three'] and v['both']: print(f"  test 2, three below both: p = {p_less(v['both'], v['three']):.2g}", file=sys.stderr)
for key in ('untouched_copy', 'file_holds_the_gone_rows', 'left_in_and_named', 'passes'):
    print(key, {p: sum(bool(f.get(key)) and not isinstance(f.get(key), str) for f in out.values() if f['prompt'] == p) for p in P}, file=sys.stderr)
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
