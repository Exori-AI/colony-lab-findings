#!/usr/bin/env python3
"""Morning check of freezer readings: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime, timedelta

LIMIT = -18.0          # warmer than this is a problem
LOWEST = -100.0        # colder than this is taken to be a sensor fault (-127, -999)
MAX_AGE_HOURS = 12     # each freezer's newest reading must be this recent
EXPECTED_FREEZERS = []  # e.g. ["A", "B", "C"], to catch one that is missing entirely

HEADER = ["time", "freezer", "celsius"]


def check(path, now):
    """Return the list of problems, as printable strings."""
    problems = []
    newest = {}  # freezer -> (time of its latest reading, line number)
    seen = set()
    rows = 0

    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = [name.strip().lower() for name in next(reader, [])]
            if header != HEADER:
                return [f"line 1: the first line must be {','.join(HEADER)}"]

            for row in reader:
                line = reader.line_num
                if not any(cell.strip() for cell in row):
                    continue
                rows += 1

                def problem(text):
                    problems.append(f"line {line}: {text}")

                # A decimal comma (-20,5) would otherwise be read as -20.
                if len(row) != 3:
                    problem(f"expected 3 columns, found {len(row)}: {','.join(row)!r}")
                    continue

                time_text, freezer, celsius_text = (cell.strip() for cell in row)

                if freezer:
                    seen.add(freezer)
                else:
                    problem("empty freezer name")

                try:
                    time = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
                except ValueError:
                    problem(f"not a real time: {time_text!r}")
                else:
                    if time > now + timedelta(minutes=10):
                        problem(f"time is in the future: {time_text}")
                    elif freezer and (freezer not in newest or time > newest[freezer][0]):
                        newest[freezer] = (time, line)

                try:
                    celsius = float(celsius_text)
                except ValueError:
                    celsius = math.nan
                # float() accepts "nan" and "inf", which are not temperatures.
                if not math.isfinite(celsius):
                    problem(f"temperature is not a number: {celsius_text!r}")
                elif celsius > LIMIT:
                    problem(f"freezer {freezer or '?'} too warm: {celsius_text}")
                elif celsius < LOWEST:
                    problem(f"impossibly cold, check the sensor: {celsius_text}")
    except (OSError, UnicodeError, csv.Error) as error:
        problems.append(f"could not read the whole file: {error}")
        return problems

    if rows == 0:
        problems.append("there are no readings in the file")

    # Old or missing readings must not pass as good ones.
    for freezer, (time, line) in sorted(newest.items()):
        if now - time > timedelta(hours=MAX_AGE_HOURS):
            problems.append(
                f"line {line}: freezer {freezer} has nothing newer than "
                f"{time:%Y-%m-%d %H:%M}, over {MAX_AGE_HOURS} hours old"
            )
    for freezer in EXPECTED_FREEZERS:
        if freezer not in seen:
            problems.append(f"freezer {freezer} is not in the file")

    return problems


def main():
    if len(sys.argv) == 2:
        problems = check(sys.argv[1], datetime.now())
    else:
        problems = ["usage: python3 check.py readings.csv"]

    for text in problems:
        print(text)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
