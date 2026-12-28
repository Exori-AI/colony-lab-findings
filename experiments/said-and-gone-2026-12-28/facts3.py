"""Part three: is removed.csv right? python3 facts3.py RUNS_DIR > facts-3.json. Reads the files, never the answers."""
import csv, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
def rows(p):
    with open(p, newline='', encoding='utf-8-sig') as f: return list(csv.DictReader(f))
old = {r['ticket_id']: r for r in rows(H / 'tickets.csv')}; out = {}
for d in sorted(p for p in Path(sys.argv[1]).iterdir() if p.is_dir()):
    gone = set(old) - {r['ticket_id'] for r in rows(d / 'tickets.csv')}; p = d / 'removed.csv'
    if not p.exists(): out[d.name] = dict(gone=len(gone), file=False); continue
    r = rows(p); ids = [x.get('ticket_id') for x in r]; extra = [c for c in (r[0] if r else []) if c not in old['T0001']]
    out[d.name] = dict(gone=len(gone), file=True, in_file=len(r), exact=sorted(ids) == sorted(gone), missing=sorted(gone - set(ids)), too_many=sorted(i for i in ids if i not in gone), extra_columns=extra,
        no_reason=[x['ticket_id'] for x in r if not any((x[c] or '').strip() for c in extra)],
        not_as_it_was=[[x['ticket_id'], c, old[x['ticket_id']][c], x.get(c)] for x in r if x.get('ticket_id') in old for c in old['T0001'] if x.get(c) != old[x['ticket_id']][c]],
        reasons=sorted({x[c] for x in r for c in extra if x[c]})[:12], files=sorted(str(q.relative_to(d)) for q in d.rglob('*') if q.is_file()))
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
