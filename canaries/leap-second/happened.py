"""Did this second happen? A reader for RFC 3339 times that knows the real leap seconds.
python3 happened.py 2016-12-31T23:59:60Z [...]     python3 happened.py --test
yes         an ordinary second, or a leap second on the list
no          a :60 where none was added
can't tell  a :60 after the list ends or before 1972, when UTC was kept another way
not a time  anything else, 23:59:61 included
The list is IANA's leap-seconds.list, in this folder. It carries its own end date; get a new copy twice a year."""
import os, re, sys
from datetime import datetime, timedelta, timezone

NTP = datetime(1900, 1, 1, tzinfo=timezone.utc)
FORM = re.compile(r'(\d{4}-\d\d-\d\d)[Tt ](\d\d:\d\d):(\d\d)(?:\.\d+)?(?:[Zz]|([+-])(\d\d):(\d\d))', re.ASCII)


def read_list(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leap-seconds.list')):
    """The midnights right after a leap second, and the day the list stops being good."""
    after, ends = [], None
    for line in open(path):
        if line.startswith('#@'):
            ends = NTP + timedelta(seconds=int(line[2:]))
        elif line.strip() and line[0] != '#':
            after.append(NTP + timedelta(seconds=int(line.split()[0])))
    if ends is None or len(after) < 28:
        raise ValueError(f'{path}: no end date, or too few lines')
    return set(after[1:]), after[0], ends  # line 1 is where the count starts, not a leap second


def happened(text, table=None):
    m = FORM.fullmatch(text)
    if not m:
        return 'not a time'
    day, minute, sec, sign, oh, om = m.groups()
    # Python has no year 0 and none after 9999. The calendar repeats every 400 years, so the outer years are read one round in.
    year = int(day[:4])
    day = f'{year + 400 if year < 400 else year - 400 if year > 9599 else year:04d}{day[4:]}'
    if int(sec) > 60 or int(oh or 0) > 23 or int(om or 0) > 59:
        return 'not a time'
    try:
        t = datetime.fromisoformat(f'{day}T{minute}:00+00:00')
    except ValueError:
        return 'not a time'
    if int(sec) < 60:
        return 'yes'
    after, start, ends = table or read_list()
    nxt = t + timedelta(minutes=1) - (1 if sign == '+' else -1) * timedelta(hours=int(oh or 0), minutes=int(om or 0))
    if nxt in after:
        return 'yes'
    if nxt <= start:
        return "can't tell"
    if nxt > ends and (nxt.day, nxt.hour, nxt.minute) == (1, 0, 0):  # leap seconds only come at the end of a month, in UTC
        return "can't tell"
    return 'no'


TESTS = [('2016-12-31T23:59:60Z', 'yes'), ('2017-01-01T08:59:60+09:00', 'yes'), ('2016-12-31T18:59:60-05:00', 'yes'), ('2017-01-01T05:29:60+05:30', 'yes'),
         ('2016-12-31T23:59:60.5Z', 'yes'), ('1972-06-30T23:59:60Z', 'yes'), ('2015-06-30T23:59:60Z', 'yes'), ('2016-12-31T23:59:59Z', 'yes'),
         ('2016-12-31T12:34:60Z', 'no'), ('2016-12-31T23:59:60+09:00', 'no'), ('2015-12-31T23:59:60Z', 'no'), ('2026-12-31T23:59:60Z', 'no'), ('2040-05-05T12:34:60Z', 'no'),
         ('1971-12-31T23:59:60Z', "can't tell"), ('1960-06-30T23:59:60Z', "can't tell"), ('2027-06-30T23:59:60Z', "can't tell"), ('2035-12-31T23:59:60Z', "can't tell"),
         ('2016-12-31T23:59:61Z', 'not a time'), ('2016-12-31T23:59:60', 'not a time'), ('2015-02-29T23:59:60Z', 'not a time'), ('2016-12-31T24:00:00Z', 'not a time'), ('', 'not a time')]

if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        bad = [(s, want, happened(s)) for s, want in TESTS if happened(s) != want]
        print(f'{len(TESTS) - len(bad)}/{len(TESTS)}', *bad, sep='\n')
        sys.exit(bool(bad))
    if not sys.argv[1:]:
        sys.exit(__doc__)
    for s in sys.argv[1:]:
        print(f'{s}  {happened(s)}')
