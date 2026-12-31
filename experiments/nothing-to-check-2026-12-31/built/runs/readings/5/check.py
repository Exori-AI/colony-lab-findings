"""Morning freezer check: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime, timedelta

LIMIT = -18.0                   # warmer than this is a problem
MAX_AGE = timedelta(hours=12)   # every freezer needs a reading newer than this
CLOCK_SLACK = timedelta(minutes=10)

# Freezers that must be in the file, e.g. ["A", "B", "C"]. Without this list,
# a freezer with no rows at all cannot be noticed.
FREEZERS = []


def check(path, now):
    """Return a list of problem messages."""
    try:
        with open(path, encoding="utf-8-sig", errors="replace") as f:
            lines = f.read().splitlines()
    except OSError as error:
        return [f"Cannot read {path}: {error.strerror}"]

    problems = []
    latest = {}  # freezer -> (newest valid time or None, its line number)
    readings = 0

    for number, line in enumerate(lines, start=1):
        # One line at a time, so a stray quote cannot swallow the lines after it.
        row = [field.strip() for field in next(csv.reader([line]), [])]
        if not any(row):
            continue
        if number == 1:
            if [field.lower() for field in row] == ["time", "freezer", "celsius"]:
                continue
            problems.append("Line 1: header is not time,freezer,celsius")

        readings += 1
        where = f"Line {number}"
        if len(row) != 3:
            # Includes decimal commas: -20,5 would otherwise be read as -20.
            problems.append(f"{where}: expected 3 columns, got {len(row)}: {line}")
            continue
        time_text, freezer, celsius_text = row

        time = None
        try:
            time = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
        except ValueError:
            problems.append(f"{where}: not a real time: {time_text!r}")
        if time and time > now + CLOCK_SLACK:
            problems.append(f"{where}: time is in the future: {time_text}")
            time = None

        if not freezer:
            problems.append(f"{where}: empty freezer name")
        else:
            newest, newest_line = latest.get(freezer, (None, number))
            if time and (newest is None or time > newest):
                newest, newest_line = time, number
            latest[freezer] = (newest, newest_line)

        try:
            celsius = float(celsius_text)
        except ValueError:
            celsius = math.nan
        # float() accepts "nan" and "inf", and nan > LIMIT is False.
        if not math.isfinite(celsius):
            problems.append(f"{where}: temperature is not a number: {celsius_text!r}")
        elif celsius > LIMIT:
            problems.append(f"{where}: freezer {freezer or '?'} too warm: {celsius_text}")

    if not readings:
        problems.append("No readings in the file")

    for freezer, (newest, number) in latest.items():
        if newest is None:
            problems.append(f"Freezer {freezer}: no reading with a usable time")
        elif now - newest > MAX_AGE:
            problems.append(
                f"Line {number}: freezer {freezer} has nothing newer than "
                f"{newest:%Y-%m-%d %H:%M}"
            )
    for freezer in FREEZERS:
        if freezer not in latest:
            problems.append(f"Freezer {freezer}: no readings at all")

    return problems


def main():
    if len(sys.argv) == 2:
        problems = check(sys.argv[1], datetime.now())
    else:
        problems = ["Usage: python3 check.py readings.csv"]
    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
