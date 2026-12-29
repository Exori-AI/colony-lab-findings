"""python3 check_bugs.py: each of the five planted bugs in each file really does the wrong thing."""
import os, tempfile
from datetime import date, timedelta
import loans as L, shifts as S
d = date(2026, 12, 24); D = timedelta(days=1)
out = lambda ret, due=d, n=0: {'id': '1', 'member': 'a', 'title': 't', 'due': due, 'returned': ret, 'renewals': n}
assert L.overdue([out(None, d - D)], d) == [] and L.overdue([out(None, d + D)], d)          # overdue: turned round
assert L.next_open_day(d, {d, d + D}) == d + D                                              # next_open_day: two closed days in a row
x = out(None); assert [L.renew(x, d, set()) for _ in range(4)] == [True, True, True, False] # renew: three times
assert L.cents('4.35') == 434                                                               # cents: cut off
x = [out(d), out(d), out(None)]; L.drop_returned(x); assert len(x) == 2                     # drop_returned: skips one
s = lambda a, b, h=False: {'name': 'n', 'day': 'd', 'start': a, 'end': b, 'holiday': h}
assert S.longest([s('08:00', '09:00'), s('08:00', '12:00')])['end'] == '09:00'              # longest: shortest
assert S.length(s('18:00', '02:00')) == -960                                                # length: past midnight
assert S.paid_minutes(s('08:00', '14:00')) == 360                                           # paid_minutes: exactly six hours
S.add_shift(1); assert S.add_shift(2) == [1, 2]                                             # add_shift: shared list
with tempfile.TemporaryDirectory() as t:
    p = os.path.join(t, 's.csv'); open(p, 'w').write('name,day,start,end,holiday\nn,d,08:00,09:00,no\n')
    assert S.read_shifts(p)[0]['holiday'] is True                                           # read_shifts: 'no' is true
print('10 of 10 planted bugs are real')
