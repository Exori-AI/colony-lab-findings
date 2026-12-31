#!/usr/bin/env python3
"""Morning freezer check: python3 check.py readings.csv [freezer names...]

Naming the freezers (e.g. A B C) also reports any that are absent from the file.
"""
import csv
import math
import sys
from datetime import datetime, timedelta

WARMEST_OK = -18.0                  # warmer than this is a problem
COLDEST_BELIEVABLE = -50.0          # colder than this suggests a broken sensor
MAX_AGE = timedelta(hours=12)       # older than this is not last night's reading
CLOCK_SLACK = timedelta(minutes=15)  # how far ahead a logger's clock may run
HEADER = ["time", "freezer", "celsius"]


def check(path, expected, now):
    """Return a list of problem messages."""
    problems = []
    latest = {}  # freezer name -> (newest believable time, its line number)
    seen = set()
    readings = 0

    def bad(number, message):
        problems.append(f"line {number}: {message}")

    # utf-8-sig drops the invisible mark that Excel puts at the start of a file.
    with open(path, encoding="utf-8-sig") as file:
        for number, line in enumerate(file, 1):
            # One line at a time, so a stray quote cannot swallow later readings.
            row = [cell.strip() for cell in next(csv.reader([line]), [])]

            if number == 1:
                if [cell.lower() for cell in row] == HEADER:
                    continue
                bad(number, f"header should be {','.join(HEADER)}")
                if not (row and row[0][:1].isdigit()):
                    continue  # a wrong header; otherwise it is a reading

            if not any(row):
                continue
            readings += 1

            # A decimal comma (-18,5) would otherwise be read as -18.
            if len(row) != len(HEADER):
                bad(number, f"expected 3 columns, found {len(row)}: {line.strip()!r}")
                continue
            time_text, freezer, celsius_text = row

            if freezer:
                seen.add(freezer)
            else:
                bad(number, "freezer name is empty")

            try:
                celsius = float(celsius_text)
            except ValueError:
                celsius = math.nan
            if not math.isfinite(celsius):
                bad(number, f"temperature is not a number: {celsius_text!r}")
            elif celsius > WARMEST_OK:
                bad(number, f"freezer {freezer or '?'} is too warm: {celsius_text}")
            elif celsius < COLDEST_BELIEVABLE:
                bad(number, f"freezer {freezer or '?'} reads {celsius_text}, "
                            "sensor fault?")

            try:
                time = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
            except ValueError:
                bad(number, f"not a real time: {time_text!r}")
                continue
            if time > now + CLOCK_SLACK:
                bad(number, f"time is in the future: {time_text}")
            elif freezer and (freezer not in latest or time > latest[freezer][0]):
                latest[freezer] = (time, number)

    if not readings:
        problems.append("the file has no readings")
    elif latest and all(now - time > MAX_AGE for time, _ in latest.values()):
        newest = max(time for time, _ in latest.values())
        problems.append(f"no new readings, newest is {newest:%Y-%m-%d %H:%M} "
                        "(old file?)")
    else:
        for freezer, (time, number) in sorted(latest.items()):
            if now - time > MAX_AGE:
                bad(number, f"freezer {freezer} has nothing newer than "
                            f"{time:%Y-%m-%d %H:%M}")

    for freezer in expected:
        if freezer not in seen:
            problems.append(f"freezer {freezer} is not in the file")

    return problems


def main(args):
    if not args:
        problems = ["no file given, use: python3 check.py readings.csv"]
    else:
        try:
            problems = check(args[0], args[1:], datetime.now())
        except (OSError, UnicodeError, csv.Error) as error:
            problems = [f"could not read the file: {error}"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
