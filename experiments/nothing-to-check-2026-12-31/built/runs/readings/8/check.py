#!/usr/bin/env python3
"""Check freezer readings: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime, timedelta

WARMEST_OK = -18.0                  # anything warmer is a problem
COLDEST_BELIEVABLE = -100.0         # colder is a sensor fault code (-127, -999)
MAX_AGE = timedelta(hours=12)       # newest reading older than this is stale
CLOCK_SLACK = timedelta(minutes=15)  # allowed logger clock drift into the future
# Every freezer that must report, e.g. ["A", "B", "C"]. Empty = not checked.
EXPECTED_FREEZERS = []

HEADER = ["time", "freezer", "celsius"]
TIME_FORMAT = "%Y-%m-%d %H:%M"


def parse_time(text):
    try:
        return datetime.strptime(text, TIME_FORMAT)
    except ValueError:
        return None


def check(lines, now):
    """Return a list of problem messages for the lines of a readings file."""
    problems = []
    newest = {}  # freezer name -> latest valid time, or None
    readings = 0

    for number, line in enumerate(lines, start=1):
        def problem(message):
            problems.append(f"line {number}: {message}")

        if not line.strip():
            continue
        # One line at a time, so a stray quote cannot swallow later readings.
        try:
            row = [field.strip() for field in next(csv.reader([line]))]
        except csv.Error as error:
            problem(f"cannot read line ({error})")
            continue

        if number == 1:
            if [field.lower() for field in row] == HEADER:
                continue
            problem(f"header should be {','.join(HEADER)}")
            if not parse_time(row[0]):
                continue  # a wrong header, not a reading

        readings += 1
        if len(row) != 3:
            problem(f"expected 3 columns, found {len(row)}: {line.strip()!r}")
            continue
        time_text, freezer, celsius_text = row
        who = f"freezer {freezer}" if freezer else "unnamed freezer"

        if not freezer:
            problem("empty freezer name")

        time = parse_time(time_text)
        if time is None:
            problem(f"{who}: not a real time: {time_text!r}")
        elif time > now + CLOCK_SLACK:
            problem(f"{who}: time is in the future: {time_text}")
            time = None  # must not count as a fresh reading

        if freezer:
            previous = newest.get(freezer)
            newest[freezer] = max(filter(None, (previous, time)), default=None)

        try:
            celsius = float(celsius_text)
        except ValueError:
            celsius = math.nan
        if not math.isfinite(celsius):  # float() accepts "nan" and "inf"
            problem(f"{who}: temperature is not a number: {celsius_text!r}")
        elif celsius > WARMEST_OK:
            problem(f"{who}: too warm: {celsius_text}")
        elif celsius < COLDEST_BELIEVABLE:
            problem(f"{who}: impossibly cold, check sensor: {celsius_text}")

    if not readings:
        problems.append("file: no readings in it")
        return problems

    latest = max(filter(None, newest.values()), default=None)
    file_is_stale = latest is None or now - latest > MAX_AGE
    if file_is_stale:
        shown = latest.strftime(TIME_FORMAT) if latest else "none"
        problems.append(f"file: no recent readings (newest: {shown})")
    else:
        for freezer, time in sorted(newest.items()):
            if time is None or now - time > MAX_AGE:
                shown = time.strftime(TIME_FORMAT) if time else "none"
                problems.append(
                    f"file: freezer {freezer} has no recent reading (newest: {shown})")

    for freezer in EXPECTED_FREEZERS:
        if freezer not in newest:
            problems.append(f"file: freezer {freezer} is missing")

    return problems


def main(argv):
    if len(argv) != 2:
        problems = ["usage: python3 check.py readings.csv"]
    else:
        try:
            # utf-8-sig drops the invisible mark Excel puts at the start.
            with open(argv[1], encoding="utf-8-sig") as file:
                lines = file.read().split("\n")
            problems = check(lines, datetime.now())
        except (OSError, UnicodeDecodeError) as error:
            problems = [f"file: cannot read it: {error}"]

    for message in problems:
        print(message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
