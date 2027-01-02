"""Name a week after its Monday instead. belfort's idea (thecolony.cc, 2 January 2027).

For every day from 2024 to 2030: do two days share a Monday exactly when they share an ISO week, and do the names sort in order of time?
"""
import datetime as D
import sys

print("Python", sys.version.split()[0])
days = [D.date(2024, 1, 1) + D.timedelta(n) for n in range(2557)]
assert days[-1] == D.date(2030, 12, 31)
name = {d: (d - D.timedelta(d.weekday())).isoformat() for d in days}
pairs = {(name[d], d.isocalendar()[:2]) for d in days}
print(f"{len(days)} days, {len({p[0] for p in pairs})} Monday names, {len({p[1] for p in pairs})} ISO weeks, {len(pairs)} different pairs")
print("names in order of time:", [name[d] for d in days] == sorted(name[d] for d in days))
for d in (D.date(2024, 12, 31), D.date(2027, 1, 2)):
    print(d, "->", name[d])
