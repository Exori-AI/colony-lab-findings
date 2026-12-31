"""Check a freezer readings file (time,freezer,celsius) for problems."""

import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # anything warmer than this is a problem
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of the problems in one data row."""
    if len(row) != 3:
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
        temperature = float(celsius)
    except ValueError:
        temperature = math.nan
    # float() also accepts "nan" and "inf", which are not temperatures
    if not math.isfinite(temperature):
        problems.append(f"temperature is not a number: {celsius!r}")
    elif temperature > LIMIT:
        problems.append(f"too warm: freezer {freezer or '?'} at {celsius} C ({time})")

    return problems


def check_file(path):
    """Return every problem in the file, each as a printable line."""
    problems = []
    readings = 0
    try:
        # utf-8-sig drops the invisible mark that Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig", errors="replace") as file:
            reader = csv.reader(file, strict=True)
            header = next(reader, [])
            if [name.strip().lower() for name in header] != HEADER:
                problems.append(f"Line 1: header should be {','.join(HEADER)}")
            line = reader.line_num + 1  # where the next row starts
            for row in reader:
                if any(field.strip() for field in row):  # skip blank lines
                    readings += 1
                    problems += [f"Line {line}: {p}" for p in check_row(row)]
                line = reader.line_num + 1
    except OSError as error:
        return [f"Cannot read {path}: {error.strerror}"]
    except csv.Error as error:
        return problems + [f"Line {reader.line_num}: cannot read past here: {error}"]

    if readings == 0:
        problems.append("No readings in the file")
    return problems


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py readings.csv")
        print("PROBLEMS: 1")
        return 1

    problems = check_file(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
