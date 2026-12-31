#!/usr/bin/env python3
"""Check freezer readings. Usage: python3 check.py readings.csv

The last line printed is always ALL GOOD or PROBLEMS: <number>.
The exit code is 0 for ALL GOOD and 1 otherwise.
"""
import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # warmer than this is a problem; exactly -18 is fine
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of the problems in one data row."""
    if len(row) != len(HEADER):
        return [f"expected 3 columns, found {len(row)}: {','.join(row)!r}"]

    time, freezer, celsius = (field.strip() for field in row)
    who = f"freezer {freezer}" if freezer else "unnamed freezer"
    problems = []

    try:
        datetime.strptime(time, "%Y-%m-%d %H:%M")
    except ValueError:
        problems.append(f"{who}: not a real time: {time!r}")

    if not freezer:
        problems.append("empty freezer name")

    try:
        value = float(celsius)
    except ValueError:
        value = math.nan
    # float() accepts "nan" and "inf", which are not temperatures.
    if not math.isfinite(value):
        problems.append(f"{who}: temperature is not a number: {celsius!r}")
    elif value > LIMIT:
        problems.append(f"{who}: too warm: {celsius} C at {time!r}")

    return problems


def check_file(path):
    """Print each problem in the file and return how many there were."""
    count = 0

    def report(message):
        nonlocal count
        count += 1
        print(message)

    line = 1  # line where the row being read starts
    try:
        # utf-8-sig drops the invisible mark that Excel puts at the start.
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                report(f"{path}: the file is empty")
                return count
            if [name.strip().lower() for name in header] != HEADER:
                report(f"line 1: the first line should be {','.join(HEADER)}")
                return count

            readings = 0
            line = reader.line_num + 1
            for row in reader:
                if any(field.strip() for field in row):  # skip blank lines
                    readings += 1
                    for problem in check_row(row):
                        report(f"line {line}: {problem}")
                line = reader.line_num + 1

            # No readings must never look like a good night.
            if readings == 0:
                report(f"{path}: there are no readings in the file")
    except csv.Error as error:
        report(f"line {line}: badly formed, nothing after this was checked: {error}")
    except (OSError, UnicodeError) as error:
        report(f"could not read all of {path}: {error}")

    return count


def main():
    if len(sys.argv) == 2:
        count = check_file(sys.argv[1])
    else:
        print("usage: python3 check.py readings.csv")
        count = 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
