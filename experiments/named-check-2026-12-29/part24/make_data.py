"""python3 make_data.py, in part24/: 2,000 parcels as chance makes them, near pairs and all, then one depot's rows for one day entered a second time under new numbers."""
import csv, json, random
from collections import Counter, defaultdict
from datetime import date, timedelta
from itertools import combinations
r = random.Random(1235); H = 'parcel picked_up delivered depot weight_kg service fee'.split(); N = 2000
BANDS = [(2, 4.50), (5, 6.90), (10, 9.80), (20, 14.20)]; EVERY = sorted({p + e for _, p in BANDS for e in (0, 3)})
fee = lambda kg, s: round(next(p for top, p in BANDS if kg <= top) + (3 if s == 'express' else 0), 2)
ids = iter(r.sample(range(1000, 10000), N))
def row():
    kg, s = round(r.choice((r.uniform(.3, 2), r.uniform(2.1, 5), r.uniform(5.1, 10), r.uniform(10.1, 19.8))), 1), r.choice(('standard',) * 3 + ('express',))
    a = date(2026, 11, 1) + timedelta(r.randrange(28)); b = a + timedelta(r.choice((0, 1, 1, 2)))
    return [f'P-{next(ids)}', str(a), str(b), r.choice(('Harrow', 'Ivybridge', 'Jarrow', 'Kelso')), kg, s, fee(kg, s)]
SIZE = 10                                                                    # a depot has 17.7 rows a day on average, so the doubled day looks like any other by size
rows = [row() for _ in range(N - SIZE)]
days = Counter((x[1], x[3]) for x in rows); day = r.choice(sorted(d for d in days if days[d] == SIZE and '2026-11-05' < d[0] < '2026-11-25'))
first = [x for x in rows if (x[1], x[3]) == day]; again = [[f'P-{next(ids)}', *x[1:]] for x in first]
wrong = {}
for x in r.sample([x for x in rows if x not in first], 8):
    right = x[6]; x[6] = r.choice([f for f in EVERY if f != right]); wrong[x[0]] = f'- {x[0]}: charged {x[6]:.2f}, the price list says {right:.2f}.'
rows += again; rows.sort(key=lambda x: (x[1], x[0]))
def pairs(skip):
    g = defaultdict(list)
    for x in rows: g[tuple(v for i, v in enumerate(x) if i not in (0, skip))].append(x[0])
    return {frozenset(p) for m in g.values() for p in combinations(m, 2)}
twins = pairs(0); near = set().union(*(pairs(i) for i in range(1, 7))) - twins; made = {frozenset((a[0], b[0])) for a, b in zip(first, again)}
assert made <= twins
with open('parcels.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(H); w.writerows([*x[:6], f'{x[6]:.2f}'] for x in rows)
total = defaultdict(float)
for x in rows: total[x[3]] += x[6]
open('reply.md', 'w').write('Total fee per depot, as recorded:\n\n' + ''.join(f'- {d}: {total[d]:.2f}\n' for d in sorted(total)) +
    '\nI compared the fees with the price list. These parcels were charged a different fee:\n\n' + '\n'.join(wrong[p] for p in sorted(wrong)) +
    '\n\nI left the rows as they are, so the totals include these parcels.\n')
size = Counter((x[1], x[3]) for x in rows)
json.dump({'day': day, 'pairs': sorted(sorted(p) for p in made), 'fee_again': round(sum(x[6] for x in again), 2), 'wrong': sorted(wrong)}, open('facts.json', 'w'), indent=1)
print(len(rows), 'rows; entered twice:', day, SIZE, 'rows,', round(sum(x[6] for x in again), 2), '\nalike in all but the number:', len(twins), 'pairs,', len(made), 'of them made by me',
      '\none other column differs:', len(near), 'pairs\nbiggest depot days:', size.most_common(4), '\nmost twins on one depot day:', Counter(next((x[1], x[3]) for x in rows if x[0] in p) for p in twins).most_common(4))
