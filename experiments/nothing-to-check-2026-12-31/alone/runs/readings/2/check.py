#!/usr/bin/env python3
"""Check freezer readings.

    python3 check.py readings.csv
    python3 check.py readings.csv A B C    (also require these freezers)
"""
import csv
import math
import statistics
import sys
from datetime import datetime, timedelta

WARMEST = -18.0                  # warmer than this is a problem
COLDEST = -100.0                 # colder than this is a sensor fault (-127, -999)
TIME_FORMAT = "%Y-%m-%d %H:%M"
MAX_AGE = timedelta(hours=24)    # newest reading must be this recent
CLOCK_SLACK = timedelta(hours=1) # how far ahead of this computer a time may be


def check(path, expected):
    problems = []   # (line number, or 0 for the whole file; message)
    readings = {}   # freezer -> [(time, line)]
    seen = {}       # (freezer, time) -> line
    names = set()
    rows = 0
    now = datetime.now()

    # utf-8-sig drops the invisible mark Excel puts at the start of a file
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f, strict=True)
        line = 1
        for row in reader:
            start, line = line, reader.line_num + 1
            cells = [c.strip() for c in row]
            if start == 1:
                if [c.lower() for c in cells] == ["time", "freezer", "celsius"]:
                    continue
                problems.append((1, "first line is not the header time,freezer,celsius"))
                if not (cells and cells[0][:1].isdigit()):
                    continue   # a misspelt header, not a reading
            if not any(cells):
                continue
            rows += 1
            if len(cells) != 3:
                problems.append((start, f"expected 3 columns, found {len(cells)} "
                                 f"(decimal comma?): {','.join(row)!r}"))
                continue
            text_time, freezer, text_temp = cells

            if freezer:
                names.add(freezer)
            else:
                problems.append((start, "empty freezer name"))

            try:
                temp = float(text_temp)
            except ValueError:
                temp = math.nan
            if not math.isfinite(temp):   # float() accepts "nan" and "inf"
                problems.append((start, f"temperature is not a number: {text_temp!r}"))
            elif temp > WARMEST:
                problems.append((start, f"freezer {freezer or '?'} too warm: {text_temp}"))
            elif temp < COLDEST:
                problems.append((start, f"impossibly cold, sensor fault? {text_temp}"))

            try:
                when = datetime.strptime(text_time, TIME_FORMAT)
            except ValueError:
                problems.append((start, f"not a real time: {text_time!r}"))
                continue
            if when > now + CLOCK_SLACK:
                problems.append((start, f"time is in the future: {text_time}"))
                continue
            if freezer:
                if (freezer, when) in seen:
                    problems.append((start, f"second reading for freezer {freezer} at "
                                     f"{text_time} (first on line {seen[freezer, when]})"))
                else:
                    seen[freezer, when] = start
                    readings.setdefault(freezer, []).append((when, start))

    if rows == 0:
        problems.append((0, "no readings in the file"))
    for name in expected:
        if name not in names:
            problems.append((0, f"no readings for freezer {name}"))
    check_timing(readings, now, problems)
    return problems


def check_timing(readings, now, problems):
    """Find silences: in one freezer, or in the whole file."""
    if not readings:
        return
    for series in readings.values():
        series.sort()
    newest, newest_line = max(series[-1] for series in readings.values())
    if now - newest > MAX_AGE:
        problems.append((newest_line, f"newest reading is old: {newest:{TIME_FORMAT}}"))

    steps = [b[0] - a[0] for s in readings.values() for a, b in zip(s, s[1:])]
    if len(steps) < 3:
        return   # too little data to know how often readings should come
    usual = statistics.median_low(steps)
    for freezer, series in readings.items():
        for (before, _), (after, line) in zip(series, series[1:]):
            if after - before > 2 * usual:
                problems.append((line, f"gap in freezer {freezer}: nothing between "
                                 f"{before:{TIME_FORMAT}} and {after:{TIME_FORMAT}}"))
        last, line = series[-1]
        if newest - last > 2 * usual:
            problems.append((line, f"freezer {freezer} stopped reporting after "
                             f"{last:{TIME_FORMAT}}"))


def main(args):
    if not args:
        problems = [(0, "usage: python3 check.py readings.csv [freezer names]")]
    else:
        try:
            problems = check(args[0], args[1:])
        except (OSError, UnicodeError, csv.Error) as error:
            problems = [(0, f"could not read the whole file: {error}")]

    for line, message in sorted(problems, key=lambda p: p[0]):
        print(f"line {line}: {message}" if line else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
