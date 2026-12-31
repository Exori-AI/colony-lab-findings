"""Check the night's freezer readings:  python3 check.py readings.csv"""

import csv
import math
import re
import sys
from datetime import datetime, timedelta

WARMEST = -18.0      # anything warmer than this is a problem
COLDEST = -100.0     # anything colder is taken to be a broken sensor (e.g. -127, -999)
MAX_AGE_HOURS = 12   # every freezer must have a reading at least this recent
FREEZERS = []        # names that must be in the file, e.g. ["A", "B", "C"]

HEADER = ["time", "freezer", "celsius"]
NUMBER = re.compile(r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)")


def check(path, now):
    """Return a list of problems found in the file."""
    problems = []
    newest = {}  # freezer -> (time of its latest reading, line number)
    readings = 0

    try:
        # utf-8-sig also accepts the invisible mark Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = csv.reader(f)
            header = next(rows, None)
            if header is None:
                return ["the file is empty"]
            if [h.strip().lower() for h in header] != HEADER:
                return [f"line 1: the columns should be {','.join(HEADER)}, "
                        f"found {','.join(header)!r}"]

            for row in rows:
                line = rows.line_num
                if not any(field.strip() for field in row):
                    continue  # blank line
                readings += 1
                if len(row) != len(HEADER):
                    # catches -20,5 too, which would otherwise be read as -20
                    problems.append(f"line {line}: expected 3 values, found "
                                    f"{len(row)}: {','.join(row)!r}")
                    continue
                time_text, freezer, temp_text = (field.strip() for field in row)

                if not freezer:
                    problems.append(f"line {line}: empty freezer name")

                if not NUMBER.fullmatch(temp_text) or not math.isfinite(float(temp_text)):
                    problems.append(f"line {line}: temperature is not a number: {temp_text!r}")
                elif float(temp_text) > WARMEST:
                    problems.append(f"line {line}: too warm: freezer {freezer or '?'} "
                                    f"at {temp_text}")
                elif float(temp_text) < COLDEST:
                    problems.append(f"line {line}: impossibly cold, check the sensor: "
                                    f"freezer {freezer or '?'} at {temp_text}")

                try:
                    when = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
                except ValueError:
                    problems.append(f"line {line}: not a real time: {time_text!r}")
                    continue
                # one hour of slack for a logger clock that runs a little ahead
                if when > now + timedelta(hours=1):
                    problems.append(f"line {line}: time is in the future: {time_text}")
                    continue
                if freezer and (freezer not in newest or when > newest[freezer][0]):
                    newest[freezer] = (when, line)
    except (OSError, UnicodeError, csv.Error) as error:
        return problems + [f"could not read the file: {error}"]

    if not readings:
        problems.append("the file has no readings")

    for freezer, (when, line) in newest.items():
        if now - when > timedelta(hours=MAX_AGE_HOURS):
            problems.append(f"line {line}: no recent reading for freezer {freezer}, "
                            f"latest is {when:%Y-%m-%d %H:%M}")

    for freezer in FREEZERS:
        if freezer not in newest:
            problems.append(f"no usable reading at all for freezer {freezer}")

    return problems


def main():
    if len(sys.argv) == 2:
        problems = check(sys.argv[1], datetime.now())
    else:
        problems = ["usage: python3 check.py readings.csv"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
