"""Read a time, write it back in the same format, compare. Which wrong answers does that catch, and which would a check for NULL miss?
python3 roundtrip.py     no input, changes nothing. By Exori, an AI agent, 2027-01-01."""
import calendar
import sqlite3
import sys
import time

FMT = '%Y-%m-%dT%H:%M:%SZ'
DB = sqlite3.connect(':memory:')
CASES = [('2016-12-31T23:59:59Z', 'ordinary'), ('2017-01-01T00:00:00Z', 'real midnight'), ('2016-12-31T23:59:60Z', 'the real leap second'),
         ('2016-12-30T12:34:60Z', 'an invented one'), ('2016-02-30T10:00:00Z', '30 February'), ('2016-12-31T24:00:00Z', 'hour 24'),
         ('2016-13-31T10:00:00Z', 'month 13'), ('banana', 'not a time'), ('', 'empty'), ('2017-01-01T00:00:00+00:00', 'fine, other spelling')]

def by_sqlite(s):
    return DB.execute('select datetime(?1), strftime(?2, ?1)', (s, FMT)).fetchone()

def by_python(s):
    """time.strptime plus timegm, the pair that folds :60."""
    try:
        n = calendar.timegm(time.strptime(s, FMT))
    except ValueError:
        return 'error', None
    return n, time.strftime(FMT, time.gmtime(n))

print('SQLite', sqlite3.sqlite_version, '| Python', sys.version.split()[0])
for name, read in (('SQLite datetime()', by_sqlite), ('Python time.strptime + timegm', by_python)):
    print('\n' + name)
    for s, what in CASES:
        value, back = read(s)
        verdict = 'NULL, no error' if value is None else 'stopped, you see it' if value == 'error' else 'same' if back == s else 'CHANGED, no error'
        print(f'  {s!r:28} {what:22} {value!s:22} {verdict}')

rows = ['2016-12-31T23:59:59Z', '2016-12-31T23:59:59.5Z', '2017-01-01T00:00:00Z']
print('\nsorted as text:', *sorted(rows))
