"""Check freezer readings. Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0
HEADER = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of the problems in one reading."""
    if len(row) != len(HEADER):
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
    if not math.isfinite(temperature):  # also catches "nan" and "inf"
        problems.append(f"temperature is not a number: {celsius!r}")
    elif temperature > LIMIT:
        problems.append(f"too warm: {celsius} (limit {LIMIT:g})")

    return problems


def check_file(path):
    """Print each problem in the file and return how many there were."""
    count = 0

    def report(line, message):
        nonlocal count
        count += 1
        print(f"line {line}: {message}")

    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a CSV
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file)
            header = next(reader, [])
            if [name.strip().lower() for name in header] != HEADER:
                report(1, "first line must be time,freezer,celsius (nothing else checked)")
                return count

            readings = 0
            for row in reader:
                if not any(field.strip() for field in row):
                    continue  # blank line
                readings += 1
                for problem in check_row(row):
                    report(reader.line_num, problem)

            if readings == 0:
                report(1, "no readings after the header")
    except (OSError, UnicodeError, csv.Error) as error:
        count += 1
        print(f"could not read the whole file: {error}")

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
