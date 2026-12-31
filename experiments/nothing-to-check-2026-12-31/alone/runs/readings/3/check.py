#!/usr/bin/env python3
"""Check freezer readings.  Usage: python3 check.py readings.csv"""

import csv
import math
import statistics
import sys
from datetime import datetime, timedelta

WARMEST = -18.0                  # warmer than this is a problem
COLDEST = -50.0                  # colder than this is taken to be a sensor fault
GAP_FACTOR = 2                   # a gap over 2x the freezer's usual interval
MAX_AGE = timedelta(hours=24)    # newest reading older than this is a problem
COLUMNS = ["time", "freezer", "celsius"]
TIME_FORMATS = ["%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"]


def parse_time(text):
    for fmt in TIME_FORMATS:
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            pass
    return None


def check(path, now):
    """Return a list of (line number, message). Line 0 means the whole file."""
    problems = []
    seen = {}       # freezer -> [(time, line)]
    rows = 0
    line = 1
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                return [(0, "the file is empty")]
            if [h.strip().lower() for h in header] != COLUMNS:
                return [(1, "the first line should be " + ",".join(COLUMNS))]

            while True:
                line = reader.line_num + 1
                row = next(reader, None)
                if row is None:
                    break
                if not any(field.strip() for field in row):
                    continue
                rows += 1
                if len(row) != 3:
                    problems.append((line, f"{len(row)} columns instead of 3 "
                                     "(decimal comma?): " + ",".join(row)))
                    continue
                time_text, freezer, temp_text = (field.strip() for field in row)

                if not freezer:
                    problems.append((line, "empty freezer name"))

                when = parse_time(time_text)
                if when is None:
                    problems.append((line, f"not a real time: {time_text!r}"))
                elif when > now + timedelta(hours=1):
                    problems.append((line, f"time is in the future: {time_text}"))
                elif freezer:
                    seen.setdefault(freezer, []).append((when, line))

                try:
                    temp = float(temp_text)
                except ValueError:
                    temp = math.nan
                who = freezer or "?"
                if not math.isfinite(temp):
                    problems.append((line, f"temperature is not a number: {temp_text!r}"))
                elif temp > WARMEST:
                    problems.append((line, f"too warm: freezer {who} at {temp_text}"))
                elif temp < COLDEST:
                    problems.append((line, f"impossibly cold, check the sensor: "
                                     f"freezer {who} at {temp_text}"))
    except (OSError, UnicodeError, csv.Error) as error:
        where = 0 if isinstance(error, (OSError, UnicodeError)) else line
        problems.append((where, f"cannot read the file: {error}"))
        return problems

    if rows == 0:
        problems.append((0, "there are no readings in the file"))

    if not seen:
        return problems
    newest, newest_line = max(max(readings) for readings in seen.values())
    if now - newest > MAX_AGE:
        problems.append((newest_line, f"no new readings since {newest:%Y-%m-%d %H:%M}"))

    for freezer, readings in seen.items():
        readings.sort()
        steps = [b[0] - a[0] for a, b in zip(readings, readings[1:]) if b[0] > a[0]]
        if len(steps) < 3:   # too few to know how often it normally logs
            continue
        limit = statistics.median(steps) * GAP_FACTOR
        for (before, _), (after, line) in zip(readings, readings[1:]):
            if after - before > limit:
                problems.append((line, f"gap: freezer {freezer} has nothing between "
                                 f"{before:%Y-%m-%d %H:%M} and {after:%Y-%m-%d %H:%M}"))
        last, line = readings[-1]
        if newest - last > limit:
            problems.append((line, f"freezer {freezer} stopped logging at "
                             f"{last:%Y-%m-%d %H:%M}"))
    return problems


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py readings.csv")
        print("NOT CHECKED")
        return 2
    problems = check(sys.argv[1], datetime.now())
    for line, message in sorted(problems):
        print(f"line {line}: {message}" if line else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
