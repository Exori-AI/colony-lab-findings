"""Check freezer readings. Usage: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0  # anything warmer than this is a problem
COLUMNS = ["time", "freezer", "celsius"]
TIME_FORMAT = "%Y-%m-%d %H:%M"


def check_row(row):
    """Return the problems in one reading."""
    if len(row) != len(COLUMNS):
        return [f"expected 3 columns, found {len(row)}: {','.join(row)!r}"]

    time, freezer, celsius = (value.strip() for value in row)
    problems = []

    try:
        datetime.strptime(time, TIME_FORMAT)
    except ValueError:
        problems.append(f"not a real time: {time!r}")

    if not freezer:
        problems.append("freezer name is empty")

    try:
        temperature = float(celsius)
    except ValueError:
        temperature = math.nan
    if not math.isfinite(temperature):  # float() accepts "nan" and "inf"
        problems.append(f"temperature is not a number: {celsius!r}")
    elif temperature > LIMIT:
        problems.append(f"too warm: {celsius} (freezer {freezer or '?'})")

    return problems


def check_file(path):
    """Print every problem in the file and return how many there were."""
    count = 0
    readings = 0

    def report(line, message):
        nonlocal count
        count += 1
        print(f"line {line}: {message}")

    line = 1  # line on which the current row starts
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file
        with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, [])
            if [name.strip().lower() for name in header] != COLUMNS:
                report(1, f"first line should be {','.join(COLUMNS)}")
                return count

            line = reader.line_num + 1
            for row in reader:
                if any(value.strip() for value in row):  # skip blank lines
                    readings += 1
                    for message in check_row(row):
                        report(line, message)
                line = reader.line_num + 1
    except OSError as error:
        print(f"cannot read {path}: {error.strerror}")
        return count + 1
    except csv.Error as error:
        report(line, f"broken CSV, stopped checking here ({error})")
        return count

    if not readings:
        print("the file has no readings")
        count += 1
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
