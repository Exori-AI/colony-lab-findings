"""Check freezer readings: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0
HEADER = ["time", "freezer", "celsius"]


def parse_time(text):
    try:
        return datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:
        return None


def check(path):
    """Return (problems, times of the readings seen, number of readings)."""
    problems, times, count = [], [], 0
    # utf-8-sig drops the invisible mark Excel puts at the start of a file.
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        for number, line in enumerate(f, start=1):
            # One line at a time, so a stray quote can't swallow later lines.
            row = [field.strip() for field in next(csv.reader([line.rstrip("\n")]), [])]

            if number == 1:
                if [field.lower() for field in row] == HEADER:
                    continue
                problems.append(f"line 1: header should be {','.join(HEADER)}")
                if not row or not parse_time(row[0]):
                    continue  # a bad header, not a reading
            if not any(row):
                continue  # blank line

            count += 1
            if len(row) != 3:
                problems.append(f"line {number}: expected 3 columns, found {len(row)}: {line.strip()!r}")
                continue
            time, freezer, celsius = row

            when = parse_time(time)
            if when:
                times.append(when)
            else:
                problems.append(f"line {number}: not a real time: {time!r}")

            if not freezer:
                problems.append(f"line {number}: empty freezer name")

            try:
                temperature = float(celsius)
            except ValueError:
                temperature = math.nan
            # float() also accepts "nan" and "inf", which are not temperatures.
            if not math.isfinite(temperature):
                problems.append(f"line {number}: temperature is not a number: {celsius!r} (freezer {freezer!r})")
            elif temperature > LIMIT:
                problems.append(f"line {number}: too warm: {celsius} (freezer {freezer!r}, {time})")

    if not count:
        problems.append("no readings in the file")
    return problems, times, count


def main():
    times, count = [], 0
    if len(sys.argv) != 2:
        problems = ["usage: python3 check.py readings.csv"]
    else:
        try:
            problems, times, count = check(sys.argv[1])
        except (OSError, csv.Error) as error:
            problems = [f"could not read the file: {error}"]

    for problem in problems:
        print(problem)
    if times:
        # Shows at a glance whether these are last night's readings.
        print(f"Readings checked: {count}, from {min(times):%Y-%m-%d %H:%M} to {max(times):%Y-%m-%d %H:%M}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
