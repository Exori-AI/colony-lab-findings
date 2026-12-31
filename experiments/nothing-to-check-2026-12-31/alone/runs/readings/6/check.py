#!/usr/bin/env python3
"""Check freezer readings. Usage: python3 check.py readings.csv"""

import csv
import re
import sys
from datetime import datetime, timedelta

MAX_CELSIUS = -18.0             # warmer than this is a problem
MIN_CELSIUS = -100.0            # colder than this is taken as a sensor fault
MAX_GAP = timedelta(hours=24)   # longest a freezer may go without a reading
CLOCK_SLACK = timedelta(hours=1)
EXPECTED_FREEZERS = []          # e.g. ["A", "B"]: each must appear in the file

HEADER = ["time", "freezer", "celsius"]


def split(line):
    """Split one line into stripped fields, or None if the quoting is broken."""
    try:
        return [field.strip() for field in next(csv.reader([line], strict=True))]
    except csv.Error:
        return None


def parse_time(text):
    if not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", text, re.ASCII):
        return None
    try:
        return datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:
        return None


def check(lines, now):
    """Return a list of (line number, message). Line 0 means the whole file."""
    if not lines:
        return [(0, "the file is empty")]
    header = split(lines[0])
    if header is None or [h.lower() for h in header] != HEADER:
        return [(1, "first line must be time,freezer,celsius (nothing else was checked)")]

    problems = []
    readings = {}   # freezer -> [(time, line number)]
    seen = {}       # (freezer, time) -> line number
    rows = 0

    for number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        rows += 1
        if "\ufffd" in line:
            problems.append((number, "unreadable characters"))
        fields = split(line)
        if fields is None or len(fields) != 3:
            problems.append((number, f"not 3 columns (decimal comma?): {line.strip()!r}"))
            continue
        time_text, freezer, temp_text = fields

        time = parse_time(time_text)
        if time is None:
            problems.append((number, f"not a real time (want YYYY-MM-DD HH:MM): {time_text!r}"))
        elif time > now + CLOCK_SLACK:
            problems.append((number, f"time is in the future: {time_text}"))
            time = None  # keep it out of the gap checks

        if not freezer:
            problems.append((number, "empty freezer name"))

        if not re.fullmatch(r"[+-]?(\d+(\.\d*)?|\.\d+)", temp_text, re.ASCII):
            problems.append((number, f"temperature is not a number: {temp_text!r}"))
        elif float(temp_text) > MAX_CELSIUS:
            problems.append((number, f"freezer {freezer or '?'} too warm: {temp_text}"))
        elif float(temp_text) < MIN_CELSIUS:
            problems.append((number, f"impossibly cold, sensor fault? {temp_text}"))

        if time and freezer:
            if (freezer, time) in seen:
                problems.append((number, f"same freezer and time as line {seen[freezer, time]}"))
            else:
                seen[freezer, time] = number
                readings.setdefault(freezer, []).append((time, number))

    if not rows:
        problems.append((0, "no readings in the file"))

    hours = MAX_GAP.total_seconds() / 3600
    newest = max((t for r in readings.values() for t, _ in r), default=None)
    for freezer, items in readings.items():
        items.sort()
        for (before, _), (after, number) in zip(items, items[1:]):
            if after - before > MAX_GAP:
                problems.append((number, f"freezer {freezer}: over {hours:g} h with no reading before this"))
        last, number = items[-1]
        if newest - last > MAX_GAP:
            problems.append((number, f"freezer {freezer} stopped reporting: last reading {last:%Y-%m-%d %H:%M}"))
    if newest and now - newest > MAX_GAP:
        problems.append((0, f"old data: newest reading is {newest:%Y-%m-%d %H:%M}"))

    for freezer in EXPECTED_FREEZERS:
        if freezer not in readings:
            problems.append((0, f"no readings for freezer {freezer}"))

    return sorted(problems, key=lambda p: p[0])


def main(argv):
    if len(argv) != 2:
        problems = [(0, "usage: python3 check.py readings.csv")]
    else:
        try:
            # utf-8-sig drops the invisible mark Excel puts at the start
            with open(argv[1], encoding="utf-8-sig", errors="replace") as f:
                problems = check(f.read().splitlines(), datetime.now())
        except OSError as error:
            problems = [(0, f"cannot read the file: {error}")]

    for number, message in problems:
        print(f"line {number}: {message}" if number else f"file: {message}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
