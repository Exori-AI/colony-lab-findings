"""Whole FAC reports in a seeded order until 2,000 rows, for one source year. python3 slice.py <findings.csv> <year> <seed> [out.csv]
Trial of the shape only: the real seed is frozen in the plan."""
import collections as C, csv, itertools, random, sys
csv.field_size_limit(10**9)
f, year, seed = sys.argv[1:4]
r = csv.DictReader(open(f, encoding='utf-8-sig', newline='')); by = C.defaultdict(list)
for x in r:
    if x['audit_year'] == year and 'CENSUS' in x['report_id']: by[x['report_id']].append(x)
ids = sorted(by); random.Random(seed).shuffle(ids); out = []
for i in ids:
    if len(out) + len(by[i]) <= 2000: out += by[i]
    if len(out) > 1980: break
g = C.defaultdict(list)
for x in out: g[x['report_id'], x['award_reference'], x['reference_number']].append(tuple(x.values()))
d = [v for v in g.values() if len(v) > 1]
one, two = C.Counter(), 0
for i in {x['report_id'] for x in out}:
    for a, b in itertools.combinations([x for x in out if x['report_id'] == i], 2):
        diff = [c for c in a if a[c] != b[c]]
        if len(diff) == 1: one[diff[0]] += 1
        two += len(diff) == 2 and 'award_reference' in diff
print(f"{year} {seed}: rows {len(out)}, reports {len({x['report_id'] for x in out})}, repeated keys {len(d)}, alike in all {sum(len(set(v)) == 1 for v in d)}; pairs differing in one column {sum(one.values())}, of these {dict(one.most_common(3))}; in award_reference and one more {two}")
if len(sys.argv) > 4:
    w = csv.DictWriter(open(sys.argv[4], 'w', newline=''), r.fieldnames); w.writeheader(); w.writerows(out)
