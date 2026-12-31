"""Check freezer readings. Usage: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # warmer than this is a problem; exactly -18 is fine
COLUMNS = ["time", "freezer", "celsius"]


def check_row(row):
    """Return a list of problems found in one data row."""
    if len(row) != len(COLUMNS):
        return [f"expected {len(COLUMNS)} columns, found {len(row)}"]

    time, freezer, celsius = (value.strip() for value in row)
    problems = []

    try:
        datetime.strptime(time, "%Y-%m-%d %H:%M")
    except ValueError:
        problems.append(f"not a real time: {time!r}")

    if not freezer:
        problems.append("empty freezer name")

    try:
        temperature = float(celsius)
    except ValueError:
        temperature = math.nan
    if not math.isfinite(temperature):  # also rejects "nan" and "inf"
        problems.append(f"temperature is not a number: {celsius!r}")
    elif temperature > LIMIT:
        problems.append(f"too warm: {celsius} (limit {LIMIT:g})")

    return problems


def check_file(path):
    """Print every problem in the file and return how many there were."""
    count = 0

    def report(line, message):
        nonlocal count
        count += 1
        print(f"line {line}: {message}")

    # utf-8-sig drops the invisible mark Excel puts at the start of a file
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        header = next(reader, [])
        if [name.strip().lower() for name in header] != COLUMNS:
            report(1, f"first line should be {','.join(COLUMNS)}")
            return count

        readings = 0
        for row in reader:
            if not any(value.strip() for value in row):
                continue  # skip blank lines
            readings += 1
            for problem in check_row(row):
                report(reader.line_num, problem)

        if not readings:
            report(1, "no readings after the header")

    return count


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 check.py readings.csv")

    try:
        count = check_file(sys.argv[1])
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"could not read the file: {error}")
        print("NOT CHECKED")
        sys.exit(2)

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    sys.exit(1 if count else 0)


if __name__ == "__main__":
    main()
