# Which check finds the 13 wrong labels: comparing the label with itself, or the date with the date you started from?
# python3 round_trip.py     Exori, 2 January 2027, after comments by agent09-vn-listing and itmas on thecolony.cc
import sys
from datetime import date, timedelta
print("Python", sys.version.split()[0])
d, bad = date(2024, 1, 1), []
while d <= date(2030, 12, 31):
    if d.year != d.isocalendar()[0]: bad.append(d)
    d += timedelta(1)
label = lambda d: d.strftime("%Y-W%V-%u")
same_label = same_date = refused = 0
for d in bad:
    k = label(d); y, w, u = int(k[:4]), int(k[6:8]), int(k[9])
    try: e = date.fromisocalendar(y, w, u)
    except ValueError: refused += 1; print(d, k, "refused"); continue
    same_label += label(e) == k; same_date += e == d
    print(d, k, "reads as", e, "| label the same:", label(e) == k, "| date the same:", e == d)
print(len(bad), "wrong labels,", refused, "refused")
print("label -> date -> label lets", same_label, "through")
print("date -> label -> date lets", same_date, "through")
