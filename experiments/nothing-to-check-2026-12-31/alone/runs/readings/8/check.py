"""Check freezer readings.

    python3 check.py readings.csv          check the file
    python3 check.py readings.csv A B C    also require freezers A, B and C

The last line printed is always ALL GOOD or PROBLEMS: <number>.
"""
import csv
import re
import sys
from datetime import datetime, timedelta

WARMEST = -18.0                  # warmer than this is a problem
COLDEST = -90.0                  # colder than this is taken to be a sensor fault
MAX_GAP = timedelta(hours=24)    # longest silence allowed from one freezer
COLUMNS = ["time", "freezer", "celsius"]


def parse_time(text):
    """Return the datetime for 'YYYY-MM-DD HH:MM', or None."""
    if not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", text, re.ASCII):
        return None
    try:
        return datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:
        return None


def check(lines, expected):
    """Return a list of (line number or None, message)."""
    problems = []
    seen = {}        # freezer -> [(time, line number)]
    names = set()    # every freezer named, even on rows with a bad time
    header_done = False
    rows = 0
    latest_allowed = datetime.now() + timedelta(days=1)

    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        # One line at a time, so a stray quote cannot swallow the lines after it.
        try:
            fields = next(csv.reader([line.rstrip("\n")], strict=True))
        except csv.Error as error:
            problems.append((number, f"cannot read this line ({error})"))
            continue
        fields = [field.strip() for field in fields]

        if not header_done:
            header_done = True
            if [field.lower() for field in fields] == COLUMNS:
                continue
            problems.append((number, "header should be time,freezer,celsius"))
            if not (fields and parse_time(fields[0])):
                continue    # a wrong header; otherwise it is a reading, so check it

        rows += 1
        if len(fields) != 3:
            problems.append((number, f"expected 3 columns, found {len(fields)}: {line.strip()!r}"))
            if len(fields) > 1:
                names.add(fields[1])
            continue
        time_text, freezer, celsius_text = fields

        if not freezer:
            problems.append((number, "freezer name is empty"))
        else:
            names.add(freezer)

        time = parse_time(time_text)
        if time is None:
            problems.append((number, f"not a real time: {time_text!r}"))
        elif time > latest_allowed:
            problems.append((number, f"time is in the future: {time_text}"))
        elif freezer:
            seen.setdefault(freezer, []).append((time, number))

        # Plain decimals only: float() would also accept nan, inf and 2_0.
        if not re.fullmatch(r"[+-]?(\d+(\.\d*)?|\.\d+)", celsius_text, re.ASCII):
            problems.append((number, f"temperature is not a number: {celsius_text!r}"))
        elif float(celsius_text) > WARMEST:
            problems.append((number, f"too warm: {celsius_text} (freezer {freezer or '?'})"))
        elif float(celsius_text) < COLDEST:
            problems.append((number, f"impossibly cold, check the sensor: {celsius_text}"))

    if rows == 0:
        problems.append((None, "the file has no readings"))

    newest = max((time for readings in seen.values() for time, _ in readings), default=None)
    if newest and datetime.now() - newest > MAX_GAP:
        problems.append((None, f"no recent readings: the newest is from {newest}"))
    for freezer, readings in seen.items():
        readings.sort()
        for (before, _), (after, number) in zip(readings, readings[1:]):
            if after - before > MAX_GAP:
                problems.append((number, f"freezer {freezer}: no readings between {before} and {after}"))
        last, number = readings[-1]
        if newest - last > MAX_GAP:
            problems.append((number, f"freezer {freezer}: readings stop at {last}, others go on to {newest}"))

    for freezer in expected:
        if freezer not in names:
            problems.append((None, f"freezer {freezer}: not in the file at all"))

    return problems


def main(args):
    if not args:
        problems = [(None, "no file given. Usage: python3 check.py readings.csv")]
    else:
        try:
            # utf-8-sig drops the marker Excel puts at the start of a file.
            with open(args[0], encoding="utf-8-sig") as file:
                problems = check(file, args[1:])
        except (OSError, UnicodeError) as error:
            problems = [(None, f"cannot read the file: {error}")]

    for number, message in sorted(problems, key=lambda p: p[0] or float("inf")):
        print(f"line {number}: {message}" if number else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
