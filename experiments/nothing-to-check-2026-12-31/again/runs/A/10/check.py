"""Check freezer readings. Usage: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # anything warmer than this is a problem
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of problems with one reading."""
    if len(row) != 3:
        return [f"expected 3 columns, found {len(row)}"]

    time, freezer, celsius = (value.strip() for value in row)
    problems = []

    try:
        datetime.strptime(time, "%Y-%m-%d %H:%M")
    except ValueError:
        problems.append(f"not a real time: {time!r}")

    if not freezer:
        problems.append("empty freezer name")

    try:
        degrees = float(celsius)
    except ValueError:
        degrees = math.nan
    if not math.isfinite(degrees):  # also catches "nan" and "inf"
        problems.append(f"temperature is not a number: {celsius!r}")
    elif degrees > LIMIT:
        problems.append(f"too warm: {celsius} (limit {LIMIT:g})")

    return problems


def check_file(path):
    """Return a list of (line number, problem) for the whole file."""
    found = []
    readings = 0
    # utf-8-sig drops the invisible mark that Excel puts at the start of a file
    with open(path, encoding="utf-8-sig", errors="replace") as file:
        for number, line in enumerate(file, start=1):
            # One line at a time, so a stray quote cannot swallow later lines
            row = next(csv.reader([line.rstrip("\n")]), [])
            if number == 1:
                if [name.strip().lower() for name in row] != HEADER:
                    return [(1, "first line should be time,freezer,celsius")]
            elif line.strip():  # blank lines are ignored
                readings += 1
                found += [(number, problem) for problem in check_row(row)]
    if readings == 0:
        found.append((1, "no readings in the file"))
    return found


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py readings.csv")

    try:
        found = check_file(sys.argv[1])
    except OSError as error:
        print(f"Cannot read the file: {error}")
        print("PROBLEMS: 1")
        sys.exit(1)

    for number, problem in found:
        print(f"Line {number}: {problem}")

    print(f"PROBLEMS: {len(found)}" if found else "ALL GOOD")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
