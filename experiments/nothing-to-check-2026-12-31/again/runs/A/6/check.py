"""Check freezer readings. Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0
COLUMNS = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of the problems in one data row."""
    if len(row) != len(COLUMNS):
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
        problems.append(f"too warm: {celsius} (limit {LIMIT:g})")

    return problems


def check_file(path):
    """Yield (line number, problem) pairs. Line number 0 means the whole file."""
    line = 1  # line on which the current record starts
    readings = 0
    try:
        # utf-8-sig drops the invisible mark that Excel puts at the start.
        with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                yield 0, "the file is empty"
                return
            if [name.strip().lower() for name in header] != COLUMNS:
                yield 1, f"first line should be {','.join(COLUMNS)}; nothing else was checked"
                return
            line = reader.line_num + 1
            for row in reader:
                if row:  # skip blank lines
                    readings += 1
                    for problem in check_row(row):
                        yield line, problem
                line = reader.line_num + 1
    except OSError as error:
        yield 0, f"cannot read the file: {error.strerror}"
        return
    except csv.Error as error:
        yield line, f"broken CSV, nothing from here on was checked: {error}"
        return

    if readings == 0:
        yield 0, "the file has no readings"


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 check.py readings.csv")

    count = 0
    for line, problem in check_file(sys.argv[1]):
        print(f"line {line}: {problem}" if line else problem)
        count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    sys.exit(1 if count else 0)


if __name__ == "__main__":
    main()
