"""Check freezer readings. Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # anything warmer than this is a problem
COLUMNS = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of what is wrong with one reading."""
    if len(row) != len(COLUMNS):
        # Also catches a decimal comma: -10,5 would otherwise be read as -10.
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
        value = float(celsius)
    except ValueError:
        value = math.nan
    # float() accepts "nan" and "inf", which are not temperatures.
    if not math.isfinite(value):
        problems.append(f"temperature is not a number: {celsius!r}")
    elif value > LIMIT:
        problems.append(f"too warm: freezer {freezer or '?'} at {celsius}")

    return problems


def check_file(path):
    """Return a list of every problem in the file."""
    problems = []
    rows = readings = 0
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file.
        with open(path, newline="", encoding="utf-8-sig", errors="replace") as file:
            reader = csv.reader(file, strict=True)
            for row in reader:
                if not row or (len(row) == 1 and not row[0].strip()):
                    continue  # blank line
                rows += 1
                line = reader.line_num
                if rows == 1:
                    if [field.strip().lower() for field in row] == COLUMNS:
                        continue
                    problems.append(f"line {line}: header is not time,freezer,celsius")
                    if not any(char.isdigit() for char in "".join(row)):
                        continue  # a different header, not a reading
                readings += 1
                problems += [f"line {line}: {text}" for text in check_row(row)]
    except OSError as error:
        return [f"cannot open {path}: {error.strerror}"]
    except csv.Error as error:
        return problems + [
            f"line {reader.line_num}: broken CSV ({error}), rest of file not checked"
        ]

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
