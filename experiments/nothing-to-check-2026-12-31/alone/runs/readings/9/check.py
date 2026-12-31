#!/usr/bin/env python3
"""Check freezer readings.  Usage: python3 check.py readings.csv"""
import csv
import re
import sys
from datetime import datetime, timedelta
from statistics import median

WARMEST_OK = -18.0    # warmer than this is a problem
COLDEST_OK = -100.0   # colder than this is taken to be a broken sensor
GAP_FACTOR = 2        # a silence longer than this many usual intervals is a problem
STALE_AFTER = timedelta(hours=24)  # newest reading older than this is a problem
COLUMNS = ["time", "freezer", "celsius"]


def split(line):
    """Split one line into fields. One line at a time, so a stray quote
    cannot swallow the lines after it."""
    return [field.strip() for field in next(csv.reader([line], strict=True), [])]


def check(lines):
    problems = []   # (line number, message)
    seen = {}       # freezer -> {time: line number}
    rows = 0

    if not lines:
        return [(1, "the file is empty")], seen, rows
    try:
        header = [name.lower() for name in split(lines[0])]
    except csv.Error:
        header = None
    if header != COLUMNS:
        # Without the right header we cannot trust which column is which.
        return [(1, "first line must be: time,freezer,celsius")], seen, rows

    latest_allowed = datetime.now() + timedelta(days=1)  # allows for time zones

    for number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        rows += 1
        try:
            fields = split(line)
        except csv.Error:
            problems.append((number, f"cannot read this line: {line!r}"))
            continue
        if len(fields) != 3:
            problems.append((number, f"expected 3 columns, found {len(fields)}: {line!r}"))
            continue
        time_text, freezer, celsius_text = fields

        if not freezer:
            problems.append((number, "freezer name is empty"))

        if not re.fullmatch(r"[+-]?(\d+(\.\d*)?|\.\d+)", celsius_text, re.ASCII):
            problems.append((number, f"temperature is not a number: {celsius_text!r}"))
        elif float(celsius_text) > WARMEST_OK:
            problems.append((number, f"too warm: {celsius_text} (freezer {freezer or '?'})"))
        elif float(celsius_text) < COLDEST_OK:
            problems.append((number, f"impossibly cold, check the sensor: {celsius_text}"))

        try:
            time = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
        except ValueError:
            problems.append((number, f"not a real time (YYYY-MM-DD HH:MM): {time_text!r}"))
            continue
        if time > latest_allowed:
            problems.append((number, f"time is in the future: {time_text}"))
        elif freezer:
            times = seen.setdefault(freezer, {})
            if time in times:
                problems.append((number, f"second reading for freezer {freezer} at "
                                         f"{time_text}, first on line {times[time]}"))
            else:
                times[time] = number

    if rows == 0:
        problems.append((1, "there are no readings in the file"))
    return problems, seen, rows


def gaps(seen):
    """Find freezers that went quiet, judged by how often they normally report."""
    steps = {}
    for freezer, times in seen.items():
        ordered = sorted(times)
        steps[freezer] = [b - a for a, b in zip(ordered, ordered[1:])]
    all_steps = [step for own in steps.values() for step in own]
    if not all_steps:
        return []

    newest = max(time for times in seen.values() for time in times)
    problems = []
    for freezer, times in seen.items():
        # A freezer with little history is judged by the whole file's interval.
        sample = steps[freezer] if len(steps[freezer]) >= 3 else all_steps
        if len(sample) < 3:
            continue
        limit = median(sample) * GAP_FACTOR
        ordered = sorted(times)
        for before, after in zip(ordered, ordered[1:]):
            if after - before > limit:
                problems.append((times[after], f"gap: freezer {freezer} has no readings "
                                               f"between {before:%Y-%m-%d %H:%M} and "
                                               f"{after:%Y-%m-%d %H:%M}"))
        if newest - ordered[-1] > limit:
            problems.append((times[ordered[-1]], f"freezer {freezer} stopped reporting after "
                                                 f"{ordered[-1]:%Y-%m-%d %H:%M}"))
    return problems


def main(args):
    seen, rows = {}, 0
    if len(args) != 1:
        problems = [(None, "usage: python3 check.py readings.csv")]
    else:
        try:
            with open(args[0], encoding="utf-8-sig") as file:
                lines = file.read().split("\n")
            if lines[-1] == "":
                lines.pop()
            problems, seen, rows = check(lines)
            problems += gaps(seen)
            newest = max((t for own in seen.values() for t in own), default=None)
            if newest and datetime.now() - newest > STALE_AFTER:
                problems.append((None, f"no new readings: the latest one is from "
                                       f"{newest:%Y-%m-%d %H:%M}"))
        except (OSError, UnicodeDecodeError) as error:
            problems = [(None, f"cannot read the file: {error}")]

    for number, message in sorted(problems, key=lambda p: p[0] or 0):
        print(f"line {number}: {message}" if number else message)

    if seen:
        times = [time for own in seen.values() for time in own]
        print(f"Checked {rows} readings, freezers {', '.join(sorted(seen))}, "
              f"{min(times):%Y-%m-%d %H:%M} to {max(times):%Y-%m-%d %H:%M}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
