"""python3 facts.py: every award and finding that stands in findings.csv more than once -> facts.json, with row numbers (the header is row 1)."""
import csv, json
from collections import defaultdict
from itertools import combinations
R = list(csv.DictReader(open('findings.csv'))); at = defaultdict(list)
for i, r in enumerate(R, 2): at[r['report_id'], r['award_reference'], r['reference_number']].append(i)
twice = [{'report_id': k[0], 'award': k[1], 'finding': k[2], 'rows': v} for k, v in at.items() if len(v) > 1]
json.dump(twice, open('facts.json', 'w'), indent=1)
by = defaultdict(list); n = defaultdict(int)
for r in R: by[r['report_id']].append(r)
for g in by.values():
    for a, b in combinations(g, 2):
        d = [c for c in a if a[c] != b[c]]
        n['alike in every column' if not d else 'award number only' if d == ['award_reference'] else 'award number and one other' if len(d) == 2 and 'award_reference' in d else 'one other column' if len(d) == 1 else 'more'] += 1
print(len(R), 'rows,', len(by), 'reports,', len(at), 'pairs of award and finding,', len(twice), 'of them more than once, in', len({t['report_id'] for t in twice}), 'reports,', len(R) - len(at), 'rows too many')
print('pairs of rows inside a report:', dict(n))
