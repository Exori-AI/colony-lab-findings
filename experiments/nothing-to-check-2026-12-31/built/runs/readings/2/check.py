#!/usr/bin/env python3
"""Morning freezer check. Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime, timedelta

WARMEST_OK = -18.0   # anything warmer than this is a problem
COLDEST_OK = -50.0   # anything colder is taken to be a broken sensor
MAX_AGE_HOURS = 12   # each freezer must have a reading at least this recent
# Freezers that must be in the file, e.g. ["A", "B", "C"]. Left empty, only
# freezers that appear somewhere in the file can be noticed as missing.
EXPECTED_FREEZERS = []

HEADER = ["time", "freezer", "celsius"]


def check(path, now):
    """Return (list of problems, number of rows read, set of freezer names)."""
    problems = []
    newest = {}  # freezer -> (latest time, line number)
    names = set()
    rows = 0

    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file.
        with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
            reader = csv.reader(f)
            end = 0
            for row in reader:
                line, end = end + 1, reader.line_num
                row = [field.strip() for field in row]
                if not any(row):
                    continue
                if line == 1:
                    if [field.lower() for field in row] == HEADER:
                        continue
                    problems.append("line 1: header should be time,freezer,celsius")
                rows += 1

                if end > line:
                    problems.append(f"line {line}: stray quote, lines {line}-{end} were not checked")
                    continue
                if len(row) != 3:
                    problems.append(f"line {line}: expected 3 columns, found {len(row)}")
                    continue
                time_text, name, temp_text = row

                if name:
                    names.add(name)
                else:
                    problems.append(f"line {line}: empty freezer name")

                try:
                    temp = float(temp_text)
                except ValueError:
                    temp = math.nan
                # float() accepts "nan" and "inf", which are not temperatures.
                if not math.isfinite(temp):
                    problems.append(f"line {line}: temperature is not a number: {temp_text!r}")
                elif temp > WARMEST_OK:
                    problems.append(f"line {line}: freezer {name!r} too warm: {temp_text}")
                elif temp < COLDEST_OK:
                    problems.append(f"line {line}: freezer {name!r} impossibly cold, sensor fault? {temp_text}")

                try:
                    when = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
                except ValueError:
                    problems.append(f"line {line}: not a real time: {time_text!r}")
                    continue
                if when > now + timedelta(hours=1):
                    problems.append(f"line {line}: time is in the future: {time_text}")
                    continue
                if name and (name not in newest or when > newest[name][0]):
                    newest[name] = (when, line)
    except (OSError, csv.Error) as error:
        problems.append(f"could not read the whole file: {error}")

    if rows == 0 and not problems:
        problems.append("there are no readings in the file")

    cutoff = now - timedelta(hours=MAX_AGE_HOURS)
    for name, (when, line) in sorted(newest.items()):
        if when < cutoff:
            problems.append(
                f"line {line}: freezer {name!r} has no reading in the last "
                f"{MAX_AGE_HOURS} hours, newest is {when:%Y-%m-%d %H:%M}"
            )
    # A file can have rows and still give no usable time for some freezer.
    for name in sorted((names | set(EXPECTED_FREEZERS)) - set(newest)):
        problems.append(f"freezer {name!r} has no reading with a usable time")

    return problems, rows, names


def main(argv):
    if len(argv) != 2:
        print("usage: python3 check.py readings.csv")
        print("PROBLEMS: 1")
        return 1
    problems, rows, names = check(argv[1], datetime.now())
    for problem in problems:
        print(problem)
    print(f"Checked {rows} readings. Freezers: {', '.join(sorted(names)) or 'none'}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
