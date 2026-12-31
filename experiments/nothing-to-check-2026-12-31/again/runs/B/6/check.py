#!/usr/bin/env python3
"""Check freezer readings. Usage: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # anything warmer than this is a problem
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of the problems in one data row."""
    if len(row) != 3:
        # Don't guess: "-20,5" would otherwise be read as -20.
        return [f"expected 3 columns, found {len(row)}: {','.join(row)}"]

    time, freezer, celsius = (value.strip() for value in row)
    problems = []

    try:
        datetime.strptime(time, "%Y-%m-%d %H:%M")
    except ValueError:
        problems.append(f"not a real time: '{time}'")

    if not freezer:
        problems.append("empty freezer name")

    try:
        temperature = float(celsius)
    except ValueError:
        temperature = math.nan
    if not math.isfinite(temperature):  # also catches "nan" and "inf"
        problems.append(f"temperature is not a number: '{celsius}'")
    elif temperature > LIMIT:
        who = f"freezer {freezer}" if freezer else "unnamed freezer"
        problems.append(f"too warm: {who} at {celsius} (limit {LIMIT:g})")

    return problems


def check_file(path):
    """Return a list of all the problems in the file, as printable lines."""
    found = []
    readings = 0
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file.
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file, strict=True)
            first = True
            line = 1  # line where the next row starts
            for row in reader:
                start, line = line, reader.line_num + 1
                if not any(value.strip() for value in row):
                    continue  # blank line
                if first:
                    first = False
                    if [value.strip().lower() for value in row] == HEADER:
                        continue
                    found.append(f"line {start}: header {','.join(HEADER)} is missing")
                    # Fall through, so a reading on this line is still checked.
                readings += 1
                found += [f"line {start}: {problem}" for problem in check_row(row)]
    except (OSError, UnicodeError) as error:
        return found + [f"cannot read the file: {error}"]
    except csv.Error as error:
        return found + [f"line {line}: broken CSV, rest of file not checked: {error}"]

    if readings == 0:
        found.append("no readings in the file")
    return found


def main():
    if len(sys.argv) == 2:
        found = check_file(sys.argv[1])
    else:
        found = ["usage: python3 check.py readings.csv"]

    for problem in found:
        print(problem)
    print(f"PROBLEMS: {len(found)}" if found else "ALL GOOD")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
