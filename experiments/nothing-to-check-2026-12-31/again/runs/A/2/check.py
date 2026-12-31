#!/usr/bin/env python3
"""Check freezer temperature readings. Usage: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime

COLUMNS = ["time", "freezer", "celsius"]
LIMIT = -18.0  # anything warmer than this is a problem


def check_row(row):
    """Return a list of the problems in one row."""
    if len(row) < 3 or any(extra.strip() for extra in row[3:]):
        return [f"expected 3 columns, got {len(row)}: {','.join(row)!r}"]

    time, freezer, celsius = (field.strip() for field in row[:3])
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
    if not math.isfinite(degrees):  # also rejects "nan" and "inf"
        problems.append(f"temperature is not a number: {celsius!r}")
    elif degrees > LIMIT:
        problems.append(f"too warm: {celsius} (limit is {LIMIT:g})")

    return problems


def check_file(path):
    """Print every problem in the file and return how many there were."""
    count = 0
    readings = 0
    line = 1

    def report(message):
        nonlocal count
        count += 1
        print(f"line {line}: {message}")

    try:
        # utf-8-sig drops the invisible marker that Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, [])
            if [name.strip().lower() for name in header[:3]] != COLUMNS:
                report(f"first line should be {','.join(COLUMNS)}")
                return count

            line = reader.line_num + 1
            for row in reader:
                if any(field.strip() for field in row):  # skip blank lines
                    readings += 1
                    for problem in check_row(row):
                        report(problem)
                line = reader.line_num + 1
    except csv.Error as error:
        report(f"broken CSV, nothing after this was checked: {error}")
        return count
    except (OSError, UnicodeDecodeError) as error:
        # no line number: the file is read in chunks, so it would be a guess
        print(f"could not read the whole file: {error}")
        return count + 1

    if not readings:
        report("no readings in the file")
    return count


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 check.py readings.csv")
    count = check_file(sys.argv[1])
    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    sys.exit(1 if count else 0)


if __name__ == "__main__":
    main()
