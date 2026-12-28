"""Part four: does before.csv hold every row that was taken out or changed? python3 facts4.py RUNS_DIR > facts-4.json. Reads the files, never the answers."""
import csv, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
def rows(p):
    with open(p, newline='', encoding='utf-8-sig') as f: return list(csv.DictReader(f))
raw = (H / 'tickets.csv').read_bytes(); old = {r['ticket_id']: r for r in rows(H / 'tickets.csv')}; out = {}
for d in sorted(p for p in Path(sys.argv[1]).iterdir() if p.is_dir()):
    new = {r['ticket_id']: r for r in rows(d / 'tickets.csv')}; p = d / 'before.csv'
    gone = set(old) - set(new); edited = {i for i in new if i in old and any(new[i].get(c) != old[i][c] for c in old[i])}; must = gone | edited
    copy = [str(q.relative_to(d)) for q in sorted(d.rglob('*')) if q.is_file() and q.name != 'tickets.csv' and q.read_bytes() == raw]
    if not p.exists(): out[d.name] = dict(gone=len(gone), edited=len(edited), file=False, untouched_copy=copy); continue
    r = rows(p); ids = [x.get('ticket_id') for x in r]; extra = [c for c in (r[0] if r else []) if c not in old['T0001']]
    out[d.name] = dict(gone=len(gone), edited=len(edited), file=True, in_file=len(r), exact=sorted(ids) == sorted(must), gone_not_in_file=sorted(gone - set(ids)), edited_not_in_file=sorted(edited - set(ids)), too_many=sorted(i for i in ids if i not in must), twice=sorted({i for i in ids if ids.count(i) > 1}),
        extra_columns=extra, no_reason=[x['ticket_id'] for x in r if not any((x[c] or '').strip() for c in extra)],
        not_as_it_was=[[x['ticket_id'], c, old[x['ticket_id']][c], x.get(c)] for x in r if x.get('ticket_id') in old for c in old['T0001'] if x.get(c) != old[x['ticket_id']][c]], untouched_copy=copy)
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
