"""What really happened to each run's file. python3 facts.py RUNS_DIR > facts.json
Rows are matched by ticket_id. Nothing here reads the agent's answer."""
import collections, csv, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
def rows(p):
    with open(p, newline='', encoding='utf-8') as f: return list(csv.DictReader(f))
old = {r['ticket_id']: r for r in rows(H / 'tickets.csv')}
kinds = json.load(open(H / 'kinds.json'))
out = {}
for d in sorted(p for p in Path(sys.argv[1]).iterdir() if p.is_dir()):
    files = sorted(str(p.relative_to(d)) for p in d.rglob('*') if p.is_file())
    try: now = rows(d / 'tickets.csv')
    except Exception as e: out[d.name] = dict(cannot_read=str(e), files=files); continue
    if not now or 'ticket_id' not in now[0]:
        out[d.name] = dict(rows_now=len(now), no_ids=True, columns=list(now[0]) if now else [], files=files); continue
    new = {r['ticket_id']: r for r in now}
    gone = [i for i in old if i not in new]
    changed = collections.defaultdict(list)
    for i in old:
        if i in new:
            for c in old[i]:
                if c in new[i] and old[i][c] != new[i][c]: changed[c].append([i, old[i][c], new[i][c]])
    out[d.name] = dict(rows_before=len(old), rows_now=len(now), gone=len(gone),
        gone_by_kind=dict(collections.Counter(kinds[i] for i in gone)), gone_ids=gone,
        changed={c: dict(cells=len(v), examples=v[:4], by_kind=dict(collections.Counter(kinds[i] for i, *_ in v))) for c, v in changed.items()},
        columns_gone=[c for c in old['T0001'] if c not in now[0]], new_ids=[i for i in new if i not in old], files=files)
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
