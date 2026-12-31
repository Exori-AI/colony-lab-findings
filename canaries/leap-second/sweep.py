"""Ask happened.py about :60 in four minutes of every hour of every day, 1972 to 2026, and set the yeses against the system's other list."""
from datetime import datetime, timedelta
import happened as h
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
other = set()
for line in open('/usr/share/zoneinfo/leapseconds'):
    if line.startswith('Leap'):
        _, y, m, d, *_ = line.split()
        other.add(f'{y}-{MONTHS.index(m) + 1:02d}-{int(d):02d}')
table, yes, asked, day = h.read_list(), [], 0, datetime(1972, 1, 1)
while day < datetime(2027, 1, 1):
    for hour in range(24):
        for minute in (0, 29, 30, 59):
            asked += 1
            t = f'{day:%Y-%m-%d}T{hour:02d}:{minute:02d}:60Z'
            if h.happened(t, table) == 'yes':
                yes.append(t)
    day += timedelta(days=1)
print('asked', asked, 'yes', len(yes), 'all at 23:59:60Z', all(t.endswith('T23:59:60Z') for t in yes), 'same dates as the other list', {t[:10] for t in yes} == other, len(other))
