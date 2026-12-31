"""Check freezer temperature readings.

Usage: python3 check.py readings.csv
"""

import csv
import math
import sys
from datetime import datetime

COLUMNS = ["time", "freezer", "celsius"]
WARMEST_OK = -18.0
TIME_FORMAT = "%Y-%m-%d %H:%M"


def check_row(row):
    """Return a list of the problems in one data row."""
    if len(row) != len(COLUMNS):
        return [f"expected 3 columns, found {len(row)}: {','.join(row)!r}"]

    time, freezer, celsius = (value.strip() for value in row)
    problems = []

    try:
        datetime.strptime(time, TIME_FORMAT)
    except ValueError:
        problems.append(f"not a real time: {time!r}")

    if not freezer:
        problems.append("empty freezer name")

    try:
        temperature = float(celsius)
    except ValueError:
        temperature = math.nan
    # float() accepts "nan" and "inf", which are not temperatures.
    if not math.isfinite(temperature):
        problems.append(f"temperature is not a number: {celsius!r}")
    elif temperature > WARMEST_OK:
        problems.append(f"too warm: {celsius} (limit {WARMEST_OK:g})")

    return problems


def check_file(path):
    """Print each problem in the file and return how many there were."""
    count = 0

    def report(line, problem):
        nonlocal count
        count += 1
        print(f"line {line}: {problem}")

    line = 1
    try:
        # utf-8-sig also copes with the marker Excel puts at the start.
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file, strict=True)

            header = next(reader, [])
            if [name.strip() for name in header] != COLUMNS:
                report(1, f"first line should be {','.join(COLUMNS)}")
                return count

            readings = 0
            line = reader.line_num + 1
            for row in reader:
                if row:  # skip blank lines
                    readings += 1
                    for problem in check_row(row):
                        report(line, problem)
                line = reader.line_num + 1

            if readings == 0:
                report(line, "no readings in the file")
    except OSError as error:
        count += 1
        print(f"cannot read {path}: {error.strerror}")
    except (UnicodeDecodeError, csv.Error) as error:
        # The rest of the file can't be checked.
        report(line, f"cannot read from here on: {error}")

    return count


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py readings.csv")
        return 2

    count = check_file(sys.argv[1])
    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
