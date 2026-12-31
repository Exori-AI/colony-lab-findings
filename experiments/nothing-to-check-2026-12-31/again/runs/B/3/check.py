#!/usr/bin/env python3
"""Check freezer readings.  Usage: python3 check.py readings.csv

The last line printed is always ALL GOOD or PROBLEMS: <number>.
"""
import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # anything warmer than this is a problem
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of the problems in one reading."""
    if len(row) != 3:
        return [f"expected 3 columns, found {len(row)}: {','.join(row)!r}"]

    time, freezer, celsius = (field.strip() for field in row)
    problems = []

    try:
        datetime.strptime(time, "%Y-%m-%d %H:%M")
    except ValueError:
        problems.append(f"not a real time: {time!r}")

    if not freezer:
        problems.append("empty freezer name")

    try:
        temperature = float(celsius)
    except ValueError:
        temperature = math.nan
    # float() also accepts "nan" and "inf", which are not temperatures.
    if not math.isfinite(temperature):
        problems.append(f"temperature is not a number: {celsius!r}")
    elif temperature > LIMIT:
        who = f"freezer {freezer}" if freezer else "unnamed freezer"
        problems.append(f"{who} too warm: {celsius} at {time}")

    return problems


def check_file(path):
    """Return a list of all the problems in the file."""
    problems = []
    readings = 0
    try:
        # utf-8-sig drops the invisible mark that Excel puts at the start.
        with open(path, encoding="utf-8-sig", errors="replace") as file:
            # One line at a time, so a stray quote cannot swallow later lines.
            for number, line in enumerate(file, start=1):
                row = next(csv.reader([line.rstrip("\n")]), [])
                if not any(field.strip() for field in row):
                    continue  # blank line
                if number == 1:
                    if [field.strip().lower() for field in row] == HEADER:
                        continue
                    problems.append(f"line 1: header should be {','.join(HEADER)}")
                readings += 1
                problems += [f"line {number}: {p}" for p in check_row(row)]
    except (OSError, csv.Error) as error:
        problems.append(f"could not read the file: {error}")
    else:
        if readings == 0:
            problems.append("no readings in the file")
    return problems


def main():
    if len(sys.argv) == 2:
        problems = check_file(sys.argv[1])
    else:
        problems = ["usage: python3 check.py readings.csv"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
