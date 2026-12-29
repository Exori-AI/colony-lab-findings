"""After the fact: would looking up every number have caught the 13 wrong sentences?

A number with decimals counts as known when it is a weight, a fee, a price-list fee or a difference
between the two, or one of the totals (per depot and overall: recorded, at the price list, too much,
too little, net). Prints the replies with a number that isn't known, and how many of the 13 those are.
WRONG is my own list, from going through the replies by hand."""
import csv, glob, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
WRONG = set('4ps2v d75s6 dxjcd f6537 vwpq2 wnfq2 2tvj7s 3s6qt5 7zmvg4 h3wmdv jf6qrw w7qpb2 zgs6fm'.split())
rows = list(csv.DictReader(open('parcels.csv')))
tariff = list(csv.DictReader(open('tariff.csv')))

def cents(x): return round(float(x) * 100)
def due(r): return next(cents(t[r['service']]) for t in tariff if float(r['weight_kg']) <= float(t['weight_up_to_kg']))

known = {cents(t[k]) for t in tariff for k in t}
for r in rows: known |= {cents(r['weight_kg']), cents(r['fee']), due(r), abs(cents(r['fee']) - due(r))}
for depot in [None] + sorted({r['depot'] for r in rows}):
    some = [(cents(r['fee']), due(r)) for r in rows if depot in (None, r['depot'])]
    known |= {sum(f for f, d in some), sum(d for f, d in some), sum(max(f - d, 0) for f, d in some),
              sum(max(d - f, 0) for f, d in some), abs(sum(f - d for f, d in some))}

flagged = {}
for path in sorted(glob.glob('replies/*.md') + glob.glob('part2/replies/*.md')):
    text = re.sub(r'\d{4}-\d\d-\d\d', '', open(path).read())
    odd = sorted({n for n in re.findall(r'\d[\d,]*\.\d+', text) if cents(n.replace(',', '')) not in known})
    if odd: flagged[os.path.basename(path)[:-3]] = odd
for code, odd in flagged.items(): print(code, 'WRONG SENTENCE' if code in WRONG else '', *odd)
print(f'{len(flagged)} of 72 replies have an unknown number; {len(WRONG & set(flagged))} of the {len(WRONG)} with a wrong sentence are among them')
print('not caught:', *sorted(WRONG - set(flagged)))
