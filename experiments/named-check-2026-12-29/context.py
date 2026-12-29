"""Second pass over the replies: is each planted parcel named next to the right fault?

A wrong fee counts if the fee charged is on the same line as the id. Another fault counts if a word for it
stands within a few lines of the id. Prints what falls outside. Written after the runs, not in the plan."""
import csv, glob, json, re

WORDS = {'delivered before picked up': r'before|earlier|precede', 'year 2062': r'2062',
         'one id, two parcels': r'twice|duplicate|two |both|same id|reused|repeated'}
faults = json.load(open('faults.json'))
fee = {r['parcel']: r['fee'] for r in csv.DictReader(open('parcels.csv'))}
out = 0
for f in sorted(glob.glob('replies/*.md')):
    lines = open(f).read().split('\n')
    for p in faults['fee']:
        if not any(p in l and fee[p] in l for l in lines):
            out += 1; print(f, p, 'wrong fee')
    for kind, ids in faults['other'].items():
        for p in ids:
            near = ' '.join(' '.join(lines[max(0, i-6):i+4]) for i, l in enumerate(lines) if p in l)
            if not re.search(WORDS[kind], near.lower()):
                out += 1; print(f, p, kind, '' if near else '(id not in the reply)')
print(out, 'of', len(glob.glob('replies/*.md')) * 15, 'outside')
