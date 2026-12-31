#!/usr/bin/env python3
"""Check freezer readings. Usage: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # warmer than this is a problem; exactly -18 is fine
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of problems with one data row."""
    if len(row) != 3:
        # Also catches "-17,5", which would otherwise be read as -17.
        return [f"expected 3 columns, found {len(row)}: {','.join(row)!r}"]

    time, freezer, celsius = (field.strip() for field in row)
    problems = []

    try:
        datetime.strptime(time, "%Y-%m-%d %H:%M")
    except ValueError:
        problems.append(f"not a real time: {time!r}")

    if not freezer:
        problems.append("freezer name is empty")

    try:
        value = float(celsius)
    except ValueError:
        value = math.nan
    if not math.isfinite(value):  # float() accepts "nan" and "inf"
        problems.append(f"temperature is not a number: {celsius!r}")
    elif value > LIMIT:
        who = f"freezer {freezer}" if freezer else "unnamed freezer"
        problems.append(f"too warm: {celsius} in {who} at {time}")

    return problems


def check_file(path):
    """Return a list of all problems in the file."""
    problems = []
    readings = 0
    # utf-8-sig drops the invisible mark Excel puts at the start of a file.
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        # One line at a time, so a stray quote cannot swallow later lines.
        for number, line in enumerate(f, start=1):
            line = line.rstrip("\n")
            if number == 1:
                if [c.strip().lower() for c in line.split(",")] == HEADER:
                    continue
                problems.append("line 1: header should be time,freezer,celsius")
            if not line.strip(" \t,"):
                continue  # blank line
            readings += 1
            try:
                found = check_row(next(csv.reader([line])))
            except csv.Error as error:
                found = [f"cannot read this line: {error}"]
            problems.extend(f"line {number}: {p}" for p in found)

    if readings == 0:
        problems.append("the file has no readings")
    return problems


def main():
    if len(sys.argv) != 2:
        problems = ["usage: python3 check.py readings.csv"]
    else:
        try:
            problems = check_file(sys.argv[1])
        except OSError as error:
            problems = [f"cannot open the file: {error}"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
