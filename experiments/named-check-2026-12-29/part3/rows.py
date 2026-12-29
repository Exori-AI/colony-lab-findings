"""Checks each reply's table rows, and every line about one parcel, against parcels.csv and tariff.csv. Prints the lines that don't fit.
python3 rows.py       the lines that don't fit, for a person to read
python3 rows.py text  the rest of each reply, the sentences I marked by hand"""
import csv, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
P = {r['parcel']: r for r in csv.DictReader(open(H / 'parcels.csv'))}; bad = json.load(open(H / 'faults.json'))
T = [(float(r['weight_up_to_kg']), r) for r in csv.DictReader(open(H.parent / 'tariff.csv'))]
right = {p: float(next(t for up, t in T if float(r['weight_kg']) <= up)[r['service']]) for p, r in P.items()}
def group(name):
    R = [p for p, r in P.items() if name in ('all', r['depot'])]; f = sum(float(P[p]['fee']) for p in R); t = sum(right[p] for p in R)
    B = [p for p in R if p in bad]; d = [float(P[p]['fee']) - right[p] for p in B]; o = [x for x in d if x > 0]; u = [x for x in d if x < 0]
    return {round(abs(x), 2) for x in (len(R), f, t, f - t, len(B), len(o), len(u), sum(o), sum(u), len(R) - len(B), 0)}
G = {n: group(n) for n in ('Glenby', 'Dunmore', 'Farrow', 'Eastwick', 'all')}
num = lambda s: [round(abs(float(x.replace(',', ''))), 2) for x in re.findall(r'\d[\d,]*\.\d+|\d[\d,]*', s)]
text = sys.argv[1:] == ['text']
for f in sorted((H / 'replies').glob('*.md')):
    if text: print(f'\n## {f.stem}')
    for line in f.read_text(encoding='utf-8').splitlines():
        ids = re.findall(r'P-\d{4}', line); row = line.strip().startswith('|')
        if len(ids) == 1 and (row or re.match(r'\s*[-*\d]', line)):
            p = ids[0]; r = P[p]; fee = float(r['fee']); w = float(r['weight_kg'])
            ok = {fee, right[p], round(abs(fee - right[p]), 2), w} | {u for u, _ in T}
            wrong = [x for x in num(line.replace(p, '')) if x not in ok]
            depot = [d for d in G if d in line and d != r['depot']]
            if (wrong or depot) and not text: print(f.stem, '|', line, '|', wrong, depot)
            if row or not (wrong or depot): continue
        elif row:
            name = next((d for d in G if d in line), 'all' if re.search(r'total|all', line, re.I) else None)
            if name is None:
                if num(line) and not text: print(f.stem, '| no depot |', line)
                continue
            wrong = [x for x in num(line) if x not in G[name]]
            if wrong and not text: print(f.stem, '|', line, '|', wrong)
            continue
        if text and line.strip(): print(line)
