"""Shows that each of the twelve planted bugs in theatre.py does the wrong thing. python3 check_bugs.py"""
import os, tempfile
from datetime import datetime as D
import theatre as t

def show(**k):
    return {'id': 1, 'title': 'x', 'start': D(2027, 1, 10, 20), 'hall': 'big', 'price': 2000, 'sold': [], **k}

now = D(2027, 1, 1, 12, 50)
late = [{'show': 1, 'seat': 'A1', 'made': D(2027, 1, 1, 12, 50)}]
first = show(sold=['A1'])
t.repeat_show(first, 2, D(2027, 1, 11, 20))
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, 'x.csv')
    open(p, 'w').write('amount\n100\n?\n200\n')
    takings = t.read_takings(p)
sales = [{'at': D(2025, 12, 1), 'price': 1}, {'at': D(2026, 12, 1), 'price': 2}]
shows = [show(id=1, sold=['A1', 'A2']), show(id=2), show(id=3, sold=['A1'])]
checks = [  # function, what it gives, what its docstring promises
    ('free_seats', t.free_seats(show(), [], now)[1], 'A2'),
    ('is_live', t.is_live(late[0], D(2027, 1, 1, 14, 0)), False),
    ('neighbours', t.neighbours(['A1', 'A2'], 2), ['A1', 'A2']),
    ('ticket_price', t.ticket_price(show(), 65), 1000),
    ('group_price', t.group_price(show(), 10), 20000),
    ('refund', t.refund(show(), 2000, now), 2000),
    ('repeat_show', first['sold'], ['A1']),
    ('find_customer', t.find_customer([{'email': 'Ann@x.org'}], 'ann@x.org'), {'email': 'Ann@x.org'}),
    ('average_stars', t.average_stars([{'stars': 0}, {'stars': 4}]), 2.0),
    ('read_takings', takings, 300),
    ('takings_by_month', len(t.takings_by_month(sales)), 2),
    ('top_shows', t.top_shows(shows, 1)[0]['id'], 1),
]
for f, got, want in checks:
    print('wrong as planned' if got != want else 'NOT WRONG', f, '| gives', got, '| should give', want)
assert all(got != want for _, got, want in checks) and len(checks) == 12
