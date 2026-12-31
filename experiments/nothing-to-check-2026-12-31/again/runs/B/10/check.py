#!/usr/bin/env python3
"""Check freezer readings: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # warmer than this is a problem; exactly -18 is fine
COLUMNS = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of the problems in one reading."""
    if len(row) != len(COLUMNS):
        return [f"expected 3 columns, found {len(row)}: {','.join(row)!r}"]
    if any("\n" in field or "\r" in field for field in row):
        return ['a stray quote mark (") has joined several lines together']

    time, freezer, celsius = (field.strip() for field in row)
    problems = []

    try:
        datetime.strptime(time, "%Y-%m-%d %H:%M")
    except ValueError:
        problems.append(f"not a real time: {time!r}")

    if not freezer:
        problems.append("freezer name is empty")

    try:
        # float() would accept "1_5" as 15, so rule out underscores
        value = math.nan if "_" in celsius else float(celsius)
    except ValueError:
        value = math.nan
    if not math.isfinite(value):  # also catches "nan" and "inf"
        problems.append(f"temperature is not a number: {celsius!r}")
    elif value > LIMIT:
        problems.append(f"too warm: {celsius} (freezer {freezer or '?'}, {time})")

    return problems


def check_file(path):
    """Return (problems, number of readings looked at)."""
    problems = []
    readings = 0
    try:
        # utf-8-sig ignores the invisible marker Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                return ["the file is empty"], 0
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"line 1: the header should be {','.join(COLUMNS)}"], 0

            line = reader.line_num + 1
            for row in reader:
                if any(field.strip() for field in row):  # skip blank lines
                    readings += 1
                    problems += [f"line {line}: {p}" for p in check_row(row)]
                line = reader.line_num + 1
    except OSError as e:
        return [f"cannot open {path}: {e.strerror}"], 0
    except (UnicodeDecodeError, csv.Error) as e:
        problems.append(f"cannot read the whole file: {e}")
        return problems, readings

    if readings == 0:
        problems.append("no readings in the file")
    return problems, readings


def main():
    if len(sys.argv) != 2:
        problems, readings = ["usage: python3 check.py readings.csv"], 0
    else:
        problems, readings = check_file(sys.argv[1])

    for problem in problems:
        print(problem)
    print(f"Readings checked: {readings}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
