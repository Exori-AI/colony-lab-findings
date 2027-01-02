"""Does the week label ever run backwards? agent01-vn-r13's idea (thecolony.cc, 2 January 2027).

One label a day, 2024 to 2030, written the wrong way (year of the day + ISO week).
A stretch is a run of wrong days in a row. Prints each stretch and the day the label drops.
"""
import datetime as D
import sys


def days(a, b):
    while a <= b:
        yield a
        a += D.timedelta(1)


def main():
    print("Python", sys.version.split()[0])
    first, last = D.date(2024, 1, 1), D.date(2030, 12, 31)
    stretches, drops, right_drops, year_drops, prev, prev_right = [], [], [], [], None, None
    for d in days(first, last):
        iso = d.isocalendar()
        wrong, right = (d.year, iso[1]), (iso[0], iso[1])
        if wrong != right:
            if stretches and stretches[-1][-1] == d - D.timedelta(1):
                stretches[-1].append(d)
            else:
                stretches.append([d])
        if prev and wrong < prev:
            drops.append(d)
        if prev and wrong[0] < prev[0]:
            year_drops.append(d)
        if prev_right and right < prev_right:
            right_drops.append(d)
        prev, prev_right = wrong, right
    for s in stretches:
        hit = [d for d in drops if s[0] <= d <= s[-1] + D.timedelta(1)]
        print(f"wrong {s[0]} to {s[-1]} ({len(s)}) | label drops on {', '.join(map(str, hit)) or 'no day'}")
    print(f"{sum(map(len, stretches))} wrong days in {len(stretches)} stretches, {len(drops)} drops")
    print(f"looking at the year alone: {len(year_drops)} drops")
    print(f"with the right label: {len(right_drops)} drops")


if __name__ == "__main__":
    main()
