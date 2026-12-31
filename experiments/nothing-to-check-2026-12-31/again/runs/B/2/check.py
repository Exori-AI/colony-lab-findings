"""Check freezer readings. Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return the problems found in one row."""
    if len(row) != 3:
        return [f"expected 3 columns, found {len(row)}: {','.join(row)}"]

    time, freezer, celsius = (field.strip() for field in row)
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
    # float() accepts "nan" and "inf", which are not temperatures.
    if not math.isfinite(temperature):
        problems.append(f"temperature is not a number: '{celsius}'")
    elif temperature > LIMIT:
        problems.append(f"too warm: {celsius} (freezer '{freezer}', {time})")

    return problems


def check_file(path):
    """Return (line number, problem) pairs for the whole file."""
    found = []
    readings = 0
    # utf-8-sig drops the invisible mark that Excel puts at the start.
    with open(path, encoding="utf-8-sig", errors="replace") as file:
        for number, line in enumerate(file, start=1):
            # One line at a time, so a stray quote can't swallow later lines.
            row = next(csv.reader([line.rstrip("\n")]), [])
            if number == 1:
                if [field.strip().lower() for field in row] == HEADER:
                    continue
                found.append((number, "first line should be: " + ",".join(HEADER)))
                # It may be a reading with the header missing, so check it too.
            if not line.strip():
                continue
            readings += 1
            found.extend((number, problem) for problem in check_row(row))

    if readings == 0:
        found.append((None, "no readings in the file"))
    return found


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py readings.csv")
        print("PROBLEMS: 1")
        return 1

    try:
        found = check_file(sys.argv[1])
    except (OSError, csv.Error) as error:
        found = [(None, f"could not read the file: {error}")]

    for number, problem in found:
        print(f"line {number}: {problem}" if number else problem)

    print(f"PROBLEMS: {len(found)}" if found else "ALL GOOD")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
