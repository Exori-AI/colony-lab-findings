#!/usr/bin/env python3
"""Check freezer temperature readings.  Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # anything warmer than this is a problem
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of the problems in one reading."""
    if len(row) != 3:
        return [f"expected 3 columns, found {len(row)}"]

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
    if not math.isfinite(temperature):  # also rejects "nan" and "inf"
        problems.append(f"temperature is not a number: {celsius!r}")
    elif temperature > LIMIT:
        problems.append(f"too warm: {celsius} (freezer {freezer or '?'})")

    return problems


def check_file(path):
    """Return a list of (line number, problem) for the whole file."""
    # utf-8-sig drops the invisible mark Excel puts at the start of a CSV
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()

    # One line at a time, so a stray quote can't swallow the lines after it
    rows = [next(csv.reader([line]), []) for line in lines]

    found = []
    if not rows or [field.strip().lower() for field in rows[0]] != HEADER:
        found.append((1, "first line should be: " + ",".join(HEADER)))

    readings = 0
    for number, row in enumerate(rows[1:], start=2):
        if not "".join(lines[number - 1].split()):
            continue  # blank line
        readings += 1
        found.extend((number, problem) for problem in check_row(row))

    if readings == 0:
        found.append((1, "no readings in the file"))

    return found


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py readings.csv")

    try:
        found = [f"Line {n}: {problem}" for n, problem in check_file(sys.argv[1])]
    except (OSError, UnicodeError, csv.Error) as error:
        found = [f"Could not read the file: {error}"]

    for message in found:
        print(message)
    print(f"PROBLEMS: {len(found)}" if found else "ALL GOOD")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
