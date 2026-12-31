#!/usr/bin/env python3
"""Check freezer readings. Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime

LIMIT = -18.0
HEADER = ["time", "freezer", "celsius"]


def check(path):
    """Return (list of problems, number of readings)."""
    problems = []
    readings = 0
    end = 0  # last line of the last row read
    try:
        with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
            reader = csv.reader(f, strict=True)

            header = next(reader, None)
            if header is None:
                return ["The file is empty"], 0
            if [name.strip().lower() for name in header] != HEADER:
                problems.append("Line 1: header is not time,freezer,celsius")

            end = reader.line_num
            for row in reader:
                line, end = end + 1, reader.line_num
                if not any(field.strip() for field in row) and end == line:
                    continue  # blank line
                readings += 1

                # A stray quote can make one row swallow several lines.
                if len(row) != 3 or end != line:
                    problems.append(f"Line {line}: broken row, expected 3 columns on one line")
                    continue

                time, freezer, celsius = (field.strip() for field in row)

                try:
                    datetime.strptime(time, "%Y-%m-%d %H:%M")
                except ValueError:
                    problems.append(f"Line {line}: not a real time: {time!r}")

                if not freezer:
                    problems.append(f"Line {line}: empty freezer name")

                try:
                    temperature = float(celsius)
                except ValueError:
                    temperature = math.nan
                # float() also accepts "nan" and "inf", which are not temperatures.
                if not math.isfinite(temperature):
                    problems.append(f"Line {line}: temperature is not a number: {celsius!r}")
                elif temperature > LIMIT:
                    problems.append(
                        f"Line {line}: freezer {freezer or '?'} too warm: {celsius} at {time}"
                    )
    except OSError as error:
        problems.append(f"Could not read the file: {error}")
        return problems, readings
    except csv.Error as error:
        problems.append(f"Line {end + 1}: could not read from here on: {error}")
        return problems, readings

    if readings == 0:
        problems.append("No readings in the file")
    return problems, readings


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py readings.csv")
        print("PROBLEMS: 1")
        return 1

    problems, readings = check(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"Readings checked: {readings}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
