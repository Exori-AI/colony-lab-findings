#!/usr/bin/env python3
"""Check freezer readings: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime, timedelta

WARMEST_OK = -18.0        # anything warmer than this is a problem
COLDEST_BELIEVABLE = -50.0  # colder is probably a broken sensor (-127, -999)
MAX_AGE_HOURS = 12        # each freezer needs a reading at least this recent
EXPECTED_FREEZERS = []    # e.g. ["A", "B"], to catch one that is missing entirely

HEADER = ["time", "freezer", "celsius"]


def parse_time(text):
    try:
        return datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:
        return None


def check(path, now):
    """Yield one message for each problem in the file."""
    newest = {}  # freezer -> (time of latest reading, its line number)
    seen = set()
    readings = 0

    # utf-8-sig also copes with the invisible mark Excel puts at the start
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f, strict=True)
        end = 0
        for row in reader:
            line, end = end + 1, reader.line_num
            row = [field.strip() for field in row]

            if line == 1:
                if [field.lower() for field in row] == HEADER:
                    continue
                yield "line 1: header should be time,freezer,celsius"
                if not (row and parse_time(row[0])):
                    continue

            if not any(row):
                continue
            readings += 1

            if end > line:
                yield f"line {line}: stray quote, it swallows lines {line} to {end}"
                continue
            if len(row) != 3:
                yield f"line {line}: expected 3 columns, found {len(row)}"
                continue

            time_text, freezer, temp_text = row
            when = parse_time(time_text)

            if not freezer:
                yield f"line {line}: freezer name is empty"
            else:
                seen.add(freezer)

            if when is None:
                yield f"line {line}: not a real time: {time_text!r}"
            elif when > now + timedelta(hours=1):
                yield f"line {line}: time is in the future: {time_text}"
            elif freezer and (freezer not in newest or when > newest[freezer][0]):
                newest[freezer] = (when, line)

            try:
                temp = float(temp_text)
            except ValueError:
                temp = math.nan
            if not math.isfinite(temp):
                yield f"line {line}: temperature is not a number: {temp_text!r}"
            elif temp > WARMEST_OK:
                yield f"line {line}: freezer {freezer or '?'} too warm: {temp_text}"
            elif temp < COLDEST_BELIEVABLE:
                yield f"line {line}: freezer {freezer or '?'} impossibly cold: {temp_text}"

    if not readings:
        yield "the file has no readings"
        return

    for freezer, (when, line) in sorted(newest.items()):
        if now - when > timedelta(hours=MAX_AGE_HOURS):
            yield (f"line {line}: freezer {freezer} has nothing newer than "
                   f"{when:%Y-%m-%d %H:%M}")

    for freezer in EXPECTED_FREEZERS:
        if freezer not in seen:
            yield f"freezer {freezer} is not in the file"


def main():
    count = 0
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: python3 check.py readings.csv")
        for problem in check(sys.argv[1], datetime.now()):
            print(problem)
            count += 1
    except (OSError, ValueError, csv.Error) as error:
        print(f"could not check the whole file: {error}")
        count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
