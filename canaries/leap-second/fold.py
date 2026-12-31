# What the reader that accepts the leap second does to two events one second apart. python3 fold.py
import calendar, sqlite3, time
events = [('2016-12-31T23:59:60Z', 'door opened'), ('2017-01-01T00:00:00Z', 'door closed')]
unix = lambda t: calendar.timegm(time.strptime(t, '%Y-%m-%dT%H:%M:%SZ'))
for t, what in events: print(t, unix(t), 'year', time.gmtime(unix(t)).tm_year, what)
print('one row per number:', {unix(t): what for t, what in events})
print('one row per text:  ', dict(events))
print('SQLite julianday():', sqlite3.connect(':memory:').execute('select julianday(?)', (events[0][0],)).fetchone()[0])
