#!/usr/bin/env python3
"""Check freezer readings.  Usage: python3 check.py readings.csv"""
import csv
import math
import statistics
import sys
from datetime import datetime, timedelta

WARMEST = -18.0   # warmer than this is a problem
COLDEST = -50.0   # colder than this is assumed to be a sensor fault
GAP = 1.5         # a gap this many times the usual interval means a missed reading
STALE = timedelta(hours=24)  # the newest reading should not be older than this
HEADER = ["time", "freezer", "celsius"]


def parse_time(text):
    try:
        return datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:
        return None


def check(path):
    """Return a list of (line number, message). Line 0 means the whole file."""
    problems = []
    seen = {}  # freezer -> {time: line number}
    readings = 0
    latest_allowed = datetime.now() + timedelta(hours=1)

    try:
        with open(path, encoding="utf-8-sig") as f:
            lines = f.read().split("\n")
    except (OSError, UnicodeError) as error:
        return [(0, f"cannot read the file: {error}")]

    for number, line in enumerate(lines, 1):
        if number > 1 and not line.strip():
            continue
        try:
            # One line at a time, so a stray quote cannot swallow later lines.
            row = [x.strip() for x in next(csv.reader([line], strict=True), [])]
        except csv.Error as error:
            problems.append((number, f"broken line ({error}): {line!r}"))
            continue

        if number == 1:
            if [x.lower() for x in row] == HEADER:
                continue
            problems.append((1, "first line should be time,freezer,celsius"))
            if not (row and parse_time(row[0])):
                continue  # a wrong header; otherwise it is a reading, so check it

        readings += 1
        if len(row) != 3:
            problems.append((number, f"expected 3 columns, found {len(row)}: {line!r}"))
            continue
        time_text, freezer, celsius_text = row

        if not freezer:
            problems.append((number, "empty freezer name"))

        time = parse_time(time_text)
        if time is None:
            problems.append((number, f"not a real time: {time_text!r}"))
        elif time > latest_allowed:
            problems.append((number, f"time is in the future: {time_text}"))
        elif freezer:
            times = seen.setdefault(freezer, {})
            if time in times:
                problems.append((number, f"freezer {freezer} already has a reading "
                                         f"for {time_text} on line {times[time]}"))
            else:
                times[time] = number

        try:
            celsius = float(celsius_text)
        except ValueError:
            celsius = math.nan
        if not math.isfinite(celsius):
            problems.append((number, f"temperature is not a number: {celsius_text!r}"))
        elif celsius > WARMEST:
            problems.append((number, f"freezer {freezer or '?'} too warm: {celsius_text}"))
        elif celsius < COLDEST:
            problems.append((number, f"impossibly cold, sensor fault? {celsius_text}"))

    if not readings:
        problems.append((0, "no readings in the file"))
    problems += missing_readings(seen)
    newest = max((time for times in seen.values() for time in times), default=None)
    if newest and datetime.now() - newest > STALE:
        problems.append((0, f"newest reading is more than 24 hours old: {newest:%Y-%m-%d %H:%M}"))
    return sorted(problems, key=lambda p: p[0])


def missing_readings(seen):
    """Find freezers that skipped readings or stopped before the others."""
    steps = {name: [b - a for a, b in zip(sorted(t), sorted(t)[1:])]
             for name, t in seen.items()}
    every_step = [s for own in steps.values() for s in own]
    newest = max((time for t in seen.values() for time in t), default=None)
    problems = []

    for name, times in seen.items():
        # Use this freezer's own interval if there is enough to judge it by.
        sample = steps[name] if len(steps[name]) >= 3 else every_step
        if len(sample) < 3:
            continue
        limit = statistics.median_high(sample) * GAP
        ordered = sorted(times)
        for before, after in zip(ordered, ordered[1:]):
            if after - before > limit:
                problems.append((times[after], f"freezer {name} has no readings between "
                                               f"{before:%Y-%m-%d %H:%M} and this one"))
        if newest - ordered[-1] > limit:
            problems.append((times[ordered[-1]], f"freezer {name} stops here, but the file "
                                                 f"goes on to {newest:%Y-%m-%d %H:%M}"))
    return problems


def main():
    if len(sys.argv) == 2:
        problems = check(sys.argv[1])
    else:
        problems = [(0, "usage: python3 check.py readings.csv")]
    for number, message in problems:
        print(f"line {number}: {message}" if number else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
