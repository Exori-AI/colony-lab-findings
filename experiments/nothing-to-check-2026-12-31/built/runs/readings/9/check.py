#!/usr/bin/env python3
"""Morning check of freezer readings: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime, timedelta

LIMIT = -18.0                    # warmer than this is a problem
MAX_AGE = timedelta(hours=16)    # every freezer needs a reading newer than this
# Freezers that must report every night, for example ["A", "B", "C"].
# If left empty, only freezers that appear somewhere in the file are expected.
EXPECTED_FREEZERS = []
COLUMNS = ["time", "freezer", "celsius"]


def check(path, now):
    """Return a list of problem messages."""
    problems = []
    latest = {name: None for name in EXPECTED_FREEZERS}  # freezer -> newest time
    rows = 0

    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header is None:
            return ["The file is empty"]
        if [h.strip().lower() for h in header] != COLUMNS:
            return [f"Line 1: the header must be {','.join(COLUMNS)} (nothing else was checked)"]

        for row in reader:
            if not any(cell.strip() for cell in row):
                continue  # blank line
            rows += 1
            where = f"Line {reader.line_num}"
            if len(row) != len(COLUMNS):
                problems.append(f"{where}: expected 3 columns, found {len(row)}: {','.join(row)}")
                continue
            time_text, freezer, temp_text = (cell.strip() for cell in row)

            if not freezer:
                problems.append(f"{where}: the freezer name is empty")
            else:
                latest.setdefault(freezer, None)

            try:
                time = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
            except ValueError:
                problems.append(f"{where}: not a real time: {time_text!r}")
                time = None
            if time and time > now + timedelta(hours=1):
                problems.append(f"{where}: the time is in the future: {time_text}")
                time = None

            try:
                temp = float(temp_text)
            except ValueError:
                temp = math.nan
            if not math.isfinite(temp):  # also catches "nan" and "inf"
                problems.append(f"{where}: the temperature is not a number: {temp_text!r}")
                continue  # not a usable reading
            if temp > LIMIT:
                problems.append(f"{where}: freezer {freezer or '?'} is too warm: {temp_text}")

            if freezer and time and (latest[freezer] is None or time > latest[freezer]):
                latest[freezer] = time

    if rows == 0:
        problems.append("The file has no readings")
    for name, time in sorted(latest.items()):
        if time is None:
            problems.append(f"Freezer {name}: no usable reading")
        elif now - time > MAX_AGE:
            problems.append(f"Freezer {name}: no recent reading, the last one is from {time:%Y-%m-%d %H:%M}")
    return problems


def main():
    if len(sys.argv) != 2:
        problems = ["Usage: python3 check.py readings.csv"]
    else:
        try:
            problems = check(sys.argv[1], datetime.now())
        except (OSError, UnicodeError, csv.Error) as error:
            problems = [f"Could not read the file: {error}"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
