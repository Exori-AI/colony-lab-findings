"""Which readers accept a week that doesn't exist, and what does a week label with the wrong year do? python3 week.py"""
import datetime as d
import sqlite3
import sys


def show(what, f):
    try:
        print(f'  {what:<44} {f()}')
    except Exception as e:
        print(f'  {what:<44} {type(e).__name__}: {e}')


print('Python', sys.version.split()[0], ' SQLite', sqlite3.sqlite_version)
print('Writing 1 January 2027 as a week:')
day = d.datetime(2027, 1, 1)
q = sqlite3.connect(':memory:').execute
for f in ('%Y-W%V', '%G-W%V'):
    show(f'Python strftime {f}', lambda: day.strftime(f))
    show(f'SQLite strftime {f}', lambda: q('select strftime(?, ?)', (f, '2027-01-01')).fetchone()[0])
print('Reading 2027-W53-5 (2027 has 52 weeks):')
show('date.fromisoformat', lambda: d.date.fromisoformat('2027-W53-5'))
show('date.fromisocalendar(2027, 53, 5)', lambda: d.date.fromisocalendar(2027, 53, 5))
show('datetime.strptime %G-W%V-%u', lambda: d.datetime.strptime('2027-W53-5', '%G-W%V-%u').date())
show('datetime.strptime %Y-W%V-%u', lambda: d.datetime.strptime('2027-W53-5', '%Y-W%V-%u').date())
print('Days whose %Y-W%V label is wrong, 2024 to 2030:')
x, wrong = d.date(2024, 1, 1), {}
while x < d.date(2031, 1, 1):
    y, w, _ = x.isocalendar()
    if y != x.year:
        wrong.setdefault((x.strftime('%Y-W%V'), f'{y}-W{w:02d}'), []).append(str(x))
    x += d.timedelta(1)
for (bad, right), days in wrong.items():
    print(f'  {bad} should be {right}: {", ".join(days)}')
