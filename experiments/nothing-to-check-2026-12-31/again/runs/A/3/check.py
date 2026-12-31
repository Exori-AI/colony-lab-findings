"""Check freezer temperature readings.

Usage: python3 check.py readings.csv
"""
import csv
import math
import sys
from datetime import datetime

COLUMNS = ["time", "freezer", "celsius"]
WARMEST_OK = -18.0


def check_row(row):
    """Return a list of the problems in one reading."""
    if len(row) != len(COLUMNS):
        # For example -20,5 instead of -20.5 makes an extra column.
        return [f"expected 3 columns, found {len(row)}: {','.join(row)!r}"]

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
    # float() also accepts "nan" and "inf", which are not readings.
    if not math.isfinite(temperature):
        problems.append(f"temperature is not a number: {celsius!r}")
    elif temperature > WARMEST_OK:
        problems.append(f"too warm: {celsius} (freezer {freezer or '?'})")

    return problems


def check_file(path):
    """Print each problem in the file and return how many there were."""
    count = 0

    def report(message):
        nonlocal count
        count += 1
        print(message)

    line = 1  # line on which the record being read starts
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file.
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file, strict=True)

            header = next(reader, [])
            if [name.strip().lower() for name in header] != COLUMNS:
                report(f"Line 1: the header should be {','.join(COLUMNS)}")
                return count

            readings = 0
            line = reader.line_num + 1
            for row in reader:
                if any(value.strip() for value in row):  # skip blank lines
                    readings += 1
                    for problem in check_row(row):
                        report(f"Line {line}: {problem}")
                line = reader.line_num + 1

            if readings == 0:
                report("The file has no readings")
    except OSError as error:
        report(f"Cannot open {path}: {error.strerror}")
    except UnicodeDecodeError:
        report(f"Cannot read {path}: it is not UTF-8 text")
    except csv.Error as error:
        report(f"Line {line}: broken CSV, stopped checking here ({error})")

    return count


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py readings.csv")

    count = check_file(sys.argv[1])
    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    sys.exit(1 if count else 0)


if __name__ == "__main__":
    main()
