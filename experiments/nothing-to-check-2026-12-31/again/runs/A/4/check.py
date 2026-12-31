"""Check freezer readings. Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime

COLUMNS = ["time", "freezer", "celsius"]
WARMEST_OK = -18.0


def check_row(row):
    """Return a list of the problems in one reading."""
    if len(row) != len(COLUMNS):
        return [f"expected 3 columns, found {len(row)}: {','.join(row)}"]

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
    # float() also accepts "nan" and "inf", which are not temperatures.
    if not math.isfinite(degrees):
        problems.append(f"temperature is not a number: {celsius!r}")
    elif degrees > WARMEST_OK:
        problems.append(f"too warm: {celsius} (limit {WARMEST_OK:g})")

    return problems


def check_file(path):
    """Return a list of (line number, problem) pairs."""
    found = []
    readings = 0
    # utf-8-sig drops the invisible mark Excel puts at the start of a file.
    with open(path, encoding="utf-8-sig") as file:
        # Each line is parsed alone, so a stray quote can't swallow later lines.
        for number, line in enumerate(file, start=1):
            row = next(csv.reader([line.rstrip("\n")]), [])
            if number == 1:
                if [name.strip() for name in row] == COLUMNS:
                    continue
                found.append((1, f"first line should be {','.join(COLUMNS)}"))
                # It may be a reading with the header missing, so check it too.
            if not any(value.strip() for value in row):
                continue  # blank line
            readings += 1
            found.extend((number, problem) for problem in check_row(row))
    if readings == 0:
        found.append((1, "no readings in the file"))
    return found


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 check.py readings.csv")

    try:
        found = [f"line {n}: {p}" for n, p in check_file(sys.argv[1])]
    except (OSError, UnicodeError, csv.Error) as error:
        found = [f"could not read the file: {error}"]

    for problem in found:
        print(problem)
    print(f"PROBLEMS: {len(found)}" if found else "ALL GOOD")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
