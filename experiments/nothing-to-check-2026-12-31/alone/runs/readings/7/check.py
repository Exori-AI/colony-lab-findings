"""Check freezer readings.  Usage: python3 check.py readings.csv"""

import csv
import math
import re
import sys
from datetime import datetime, timedelta

WARMEST = -18.0                  # warmer than this is a problem
COLDEST = -100.0                 # colder than this is taken to be a sensor fault
MAX_GAP = timedelta(hours=24)    # longest allowed silence from one freezer
CLOCK_SLACK = timedelta(hours=1)  # how far ahead of this computer a time may be
HEADER = ["time", "freezer", "celsius"]


def parse_time(text):
    """Return the datetime for 'YYYY-MM-DD HH:MM', or None."""
    if not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", text):
        return None
    try:
        return datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:  # for example 30 February or 24:00
        return None


def check(lines, now):
    """Return a list of (line number, message)."""
    problems = []
    seen = {}  # freezer -> {time: line number}
    rows = 0

    for number, line in enumerate(lines, 1):
        # One line at a time, so a stray quote cannot swallow the lines after it.
        fields = [f.strip() for f in next(csv.reader([line.rstrip("\r\n")]), [])]

        if number == 1:
            if [f.lower() for f in fields] == HEADER:
                continue
            problems.append((1, "header should be time,freezer,celsius"))
            if not (fields and fields[0][:1].isdigit()):
                continue  # a wrong header; otherwise it is a reading

        if not line.strip():
            continue
        rows += 1

        if len(fields) != 3:
            problems.append((number, f"expected 3 columns, found {len(fields)} "
                                     "(decimal comma?)"))
            continue
        time_text, freezer, celsius_text = fields

        time = parse_time(time_text)
        if time is None:
            problems.append((number, f"not a real time: {time_text!r}"))
        elif time > now + CLOCK_SLACK:
            problems.append((number, f"time is in the future: {time_text}"))

        if not freezer:
            problems.append((number, "freezer name is empty"))

        try:
            celsius = float(celsius_text)
        except ValueError:
            celsius = math.nan
        if not math.isfinite(celsius):
            problems.append((number, f"temperature is not a number: {celsius_text!r}"))
        elif celsius > WARMEST:
            problems.append((number, f"freezer {freezer or '?'} too warm: {celsius_text}"))
        elif celsius < COLDEST:
            problems.append((number, f"impossibly cold, sensor fault? {celsius_text}"))

        if time is not None and freezer:
            times = seen.setdefault(freezer, {})
            if time in times:
                problems.append((number, f"freezer {freezer} already has a reading "
                                         f"for this time on line {times[time]}"))
            else:
                times[time] = number

    if rows == 0:
        problems.append((1, "the file has no readings"))

    for freezer, times in seen.items():
        ordered = sorted(times)
        for before, after in zip(ordered, ordered[1:]):
            if after - before > MAX_GAP:
                problems.append((times[after], f"freezer {freezer} has no readings "
                                               f"between {before} and {after}"))
        last = ordered[-1]
        if now - last > MAX_GAP:
            problems.append((times[last], f"freezer {freezer} has nothing newer "
                                          f"than {last}"))

    return sorted(problems, key=lambda p: p[0])


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py readings.csv")
        print("PROBLEMS: 1")
        return 2
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file.
        with open(sys.argv[1], encoding="utf-8-sig", errors="replace") as f:
            problems = check(f, datetime.now())
    except (OSError, csv.Error) as error:
        print(f"cannot read the file: {error}")
        print("PROBLEMS: 1")
        return 2

    for number, message in problems:
        print(f"line {number}: {message}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
