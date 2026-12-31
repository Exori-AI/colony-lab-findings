#!/usr/bin/env python3
"""Check freezer readings: python3 check.py readings.csv"""
import csv
import math
import re
import sys
from datetime import datetime, timedelta

LIMIT = -18.0                  # warmer than this is a problem
MAX_GAP = timedelta(hours=24)  # longer than this without a reading is a problem
HEADER = ["time", "freezer", "celsius"]


def parse_time(text):
    """Return a datetime for 'YYYY-MM-DD HH:MM', or None if it isn't one."""
    if not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", text, re.ASCII):
        return None
    try:
        return datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:  # e.g. 30 February or 25:00
        return None


def parse_temperature(text):
    """Return a float for a plain number such as -20.5, or None."""
    if not re.fullmatch(r"[+-]?(\d+(\.\d*)?|\.\d+)", text, re.ASCII):
        return None
    value = float(text)
    return value if math.isfinite(value) else None


def split_line(line):
    """Split one line of CSV into stripped fields, or None if it is broken."""
    try:
        return [field.strip() for field in next(csv.reader([line], strict=True), [])]
    except csv.Error:
        return None


def check(lines, now):
    """Return a list of (line number, message). Line 0 means the whole file."""
    problems = []
    seen = {}      # (freezer, time) -> first line number
    readings = {}  # freezer -> [(time, line number)]
    rows = 0

    if not lines:
        return [(0, "the file is empty")]
    header = split_line(lines[0])
    if header is None or [name.lower() for name in header] != HEADER:
        return [(1, f"first line must be {','.join(HEADER)}, nothing else was checked")]

    for number, line in enumerate(lines[1:], start=2):
        fields = split_line(line)
        if fields is not None and not any(fields):
            continue  # blank line
        rows += 1
        if fields is None or len(fields) != 3:
            # A decimal comma (-20,5) lands here instead of being read as -20.
            problems.append((number, f"not exactly 3 columns: {line.strip()!r}"))
            continue
        time_text, freezer, temperature_text = fields

        time = parse_time(time_text)
        if time is None:
            problems.append((number, f"not a real time (YYYY-MM-DD HH:MM): {time_text!r}"))
        elif time > now:
            problems.append((number, f"time is in the future: {time_text}"))

        if not freezer:
            problems.append((number, "freezer name is empty"))

        temperature = parse_temperature(temperature_text)
        if temperature is None:
            problems.append((number, f"temperature is not a number: {temperature_text!r}"))
        elif temperature > LIMIT:
            problems.append((number, f"too warm: {temperature_text} in freezer {freezer or '?'}"))

        if time is not None and freezer:
            if (freezer, time) in seen:
                problems.append((number, f"same freezer and time as line {seen[freezer, time]}"))
            else:
                seen[freezer, time] = number
                if time <= now:
                    readings.setdefault(freezer, []).append((time, number))

    if rows == 0:
        problems.append((0, "there are no readings"))

    hours = MAX_GAP.total_seconds() / 3600
    for freezer, items in readings.items():
        items.sort()
        for (before, _), (after, number) in zip(items, items[1:]):
            if after - before > MAX_GAP:
                problems.append((number, f"freezer {freezer}: more than {hours:g} h "
                                         f"without a reading before this one"))
        last, number = items[-1]
        if now - last > MAX_GAP:
            problems.append((number, f"freezer {freezer}: no reading for more than "
                                     f"{hours:g} h, the last is {last:%Y-%m-%d %H:%M}"))

    return sorted(problems, key=lambda problem: problem[0])


def main(arguments):
    if len(arguments) != 1:
        problems = [(0, "usage: python3 check.py readings.csv")]
    else:
        try:
            # utf-8-sig drops the invisible mark Excel puts at the start.
            with open(arguments[0], encoding="utf-8-sig") as file:
                lines = file.read().split("\n")
            if lines[-1] == "":
                lines.pop()
            problems = check(lines, datetime.now())
        except (OSError, UnicodeError) as error:
            problems = [(0, f"could not read the file: {error}")]

    for number, message in problems:
        print(f"line {number}: {message}" if number else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
