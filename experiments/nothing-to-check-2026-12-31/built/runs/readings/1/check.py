#!/usr/bin/env python3
"""Morning check of freezer readings.  Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime, time, timedelta

LIMIT = -18.0    # warmer than this is a problem
LOWEST = -100.0  # colder than this is taken to be a broken sensor

# Freezers that must report every night, e.g. ["A", "B"]. Any freezer already
# in the file is expected too; list them here if the file only holds one night.
EXPECTED_FREEZERS = []


def check(path, now):
    """Return a list of problem messages for the file."""
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().split("\n")

    problems = []
    latest = {}  # freezer -> (newest valid time or None, its line number)
    readings = 0
    header_seen = False

    for number, line in enumerate(lines, start=1):
        # One line at a time, so a stray quote cannot swallow the lines after it.
        row = [field.strip() for field in next(csv.reader([line]), [])]
        if not any(row):
            continue

        def problem(message):
            problems.append(f"line {number}: {message}")

        if not header_seen:
            header_seen = True
            if [field.lower() for field in row] == ["time", "freezer", "celsius"]:
                continue
            problem("the first line should be time,freezer,celsius")

        readings += 1
        if len(row) != 3:
            problem(f"expected 3 columns, found {len(row)}: {line.strip()!r}")
            continue
        when_text, freezer, celsius_text = row

        try:
            when = datetime.strptime(when_text, "%Y-%m-%d %H:%M")
        except ValueError:
            when = None
            problem(f"not a real time: {when_text!r}")
        # A mistyped year would otherwise make a silent freezer look up to date.
        if when and when > now + timedelta(minutes=10):
            problem(f"time is in the future: {when_text}")
            when = None

        if not freezer:
            problem("empty freezer name")
        elif freezer not in latest or (
            when and (latest[freezer][0] is None or when > latest[freezer][0])
        ):
            latest[freezer] = (when, number)

        try:
            celsius = float(celsius_text)
        except ValueError:
            celsius = math.nan
        who = f"freezer {freezer or '?'}"
        if not math.isfinite(celsius):  # also catches "nan" and "inf"
            problem(f"{who}: temperature is not a number: {celsius_text!r}")
        elif celsius > LIMIT:
            problem(f"{who}: too warm, {celsius_text} (limit {LIMIT:g})")
        elif celsius < LOWEST:
            problem(f"{who}: impossibly cold, {celsius_text} (check the sensor)")

    # "Last night" means anything since noon yesterday.
    since = datetime.combine(now.date() - timedelta(days=1), time(12, 0))
    if not readings:
        problems.append("file: there are no readings in it")
    for freezer, (when, number) in latest.items():
        if when is None or when < since:
            last = f"last one {when:%Y-%m-%d %H:%M}" if when else "no usable time"
            problems.append(
                f"line {number}: freezer {freezer}: no reading from last night ({last})"
            )
    for freezer in EXPECTED_FREEZERS:
        if freezer not in latest:
            problems.append(f"file: freezer {freezer}: no readings at all")

    return problems


def main():
    if len(sys.argv) != 2:
        problems = ["usage: python3 check.py readings.csv"]
    else:
        try:
            problems = check(sys.argv[1], datetime.now())
        except (OSError, UnicodeError, csv.Error) as error:
            problems = [f"could not read the file: {error}"]

    for message in problems:
        print(message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
