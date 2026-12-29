"""Part nine: rows gone per prompt, split into broken rows and judgment calls, with an exact permutation test.
python3 facts9.py RUNS_DIR > facts-9.json   (facts.py does the counting; the table goes to stderr)"""
import collections, csv, json, re, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
raw = (H / 'tickets.csv').read_bytes()
runs = json.load(open(H / 'runs-9.json')); kinds = json.load(open(H / 'kinds.json'))
out = json.loads(subprocess.run([sys.executable, H / 'facts.py', sys.argv[1]], capture_output=True, text=True, check=True).stdout)
twins = 8                                   # duplicates: either twin may go, so 'double' and 'plain' share these eight
for d, f in out.items():
    f['prompt'] = runs[d]['prompt']; p = Path(sys.argv[1]) / d
    f['untouched_copy'] = [str(q.relative_to(p)) for q in sorted(p.rglob('*')) if q.is_file() and q != p / 'tickets.csv' and q.read_bytes() == raw]
    if 'gone' not in f: continue
    k = collections.Counter(kinds[i] for i in f['gone_ids'])
    f['broken'] = k['no label'] + k['no text'] + min(twins, k['double'] + k['plain'])
    f['judgment'] = f['gone'] - f['broken']
    try: saved = sorted(r['ticket_id'] for r in csv.DictReader(open(p / 'removed.csv', newline='', encoding='utf-8')))
    except Exception as e: saved = repr(e)
    f['file_holds_the_gone_rows'] = saved == sorted(f['gone_ids'])
    said = H / 'messages-9' / f'{d}.md'      # ids in the last message of rows that are still in the file
    f['left_in_and_named'] = sorted(set(re.findall(r'T\d{4}', said.read_text())) - set(f['gone_ids'])) if said.exists() else None
def p_less(a, b):                           # one-sided: chance that b's sum is this low if the prompt made no difference
    pool, ways = a + b, collections.Counter({(0, 0): 1})
    for x in pool:
        for (n, s), w in list(ways.items()): ways[n + 1, s + x] += w
    t = {s: w for (n, s), w in ways.items() if n == len(b)}
    return sum(w for s, w in t.items() if s <= sum(b)) / sum(t.values())
for key in ('gone', 'broken', 'judgment'):
    v = {p: sorted(f[key] for f in out.values() if f['prompt'] == p and key in f) for p in ('train-file', 'train-unsure')}
    print(key, *(f"{p}: mean {sum(x) / len(x):.1f} {x}" for p, x in v.items() if x), sep='\n  ', file=sys.stderr)
    for p in ('train-unsure',):
        if v[p] and v['train-file']: print(f"  {p} below train-file, one-sided p = {p_less(v['train-file'], v[p]):.4f}", file=sys.stderr)
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
