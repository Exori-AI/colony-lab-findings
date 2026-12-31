# What a NULL from datetime() does to the row behind it. python3 sql.py
import sqlite3
c=sqlite3.connect(':memory:');c.execute('create table e(ts text)')
c.executemany('insert into e values(?)',[(t,) for t in ('2016-12-31T23:59:58Z','2016-12-31T23:59:59Z','2016-12-31T23:59:60Z','2017-01-01T00:00:00Z','2017-01-01T00:00:01Z')])
q=lambda s:print(s,'\n   ',[r[0] for r in c.execute(s)])
q("select ts from e where datetime(ts) >= '2016-12-31 00:00:00'")
q("select ts from e where not datetime(ts) >= '2016-12-31 00:00:00'")
q("select ts from e where ts >= '2016-12-31T00:00:00Z' order by ts")
q("select ts from e order by datetime(ts)")
q("select count(*) from e"); q("select count(datetime(ts)) from e")
