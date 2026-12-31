"""Morning check of freezer readings.  Usage: python3 check.py readings.csv"""

import csv
import math
import sys
from datetime import datetime, timedelta

LIMIT = -18.0        # warmer than this is a problem
SENSOR_FLOOR = -100  # colder than this is taken to be a sensor fault
MAX_AGE_HOURS = 18   # each freezer's newest reading must be at least this recent
# Put your freezer names here, e.g. ["A", "B"], so that one which is
# missing from the file altogether is reported too.
FREEZERS = []

COLUMNS = ["time", "freezer", "celsius"]


def check(path, now):
    """Return a list of problems found in the file."""
    problems = []
    newest = {name: None for name in FREEZERS}  # freezer -> latest good time
    readings = 0

    # utf-8-sig also accepts the invisible mark that Excel puts at the start.
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f, strict=True)
        header = next(reader, [])
        if [c.strip().lower() for c in header] != COLUMNS:
            return [f"line 1: first line must be {','.join(COLUMNS)}"]

        end = reader.line_num
        for row in reader:
            line, end = end + 1, reader.line_num
            row = [c.strip() for c in row]
            if not any(row):
                continue
            readings += 1
            # A decimal comma (-18,5) would otherwise be read as -18.
            if len(row) != len(COLUMNS):
                problems.append(f"line {line}: expected 3 columns, found {len(row)}")
                continue
            time_text, freezer, temp_text = row

            if freezer:
                newest.setdefault(freezer, None)
            else:
                problems.append(f"line {line}: freezer name is empty")

            try:
                time = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
            except ValueError:
                problems.append(f"line {line}: not a real time: {time_text!r}")
            else:
                if time > now + timedelta(hours=1):
                    problems.append(f"line {line}: time is in the future: {time_text}")
                elif freezer and (newest[freezer] is None or time > newest[freezer]):
                    newest[freezer] = time

            try:
                temp = float(temp_text)
            except ValueError:
                temp = math.nan
            # float() accepts "nan" and "inf", so test for those as well.
            if not math.isfinite(temp):
                problems.append(f"line {line}: temperature is not a number: {temp_text!r}")
            elif temp > LIMIT:
                problems.append(f"line {line}: freezer {freezer or '?'} too warm: {temp_text}")
            elif temp < SENSOR_FLOOR:
                problems.append(f"line {line}: impossibly cold, check sensor: {temp_text}")

    if not readings:
        problems.append("the file has no readings")

    for freezer, time in newest.items():
        if time is None:
            problems.append(f"freezer {freezer}: no reading with a usable time")
        elif now - time > timedelta(hours=MAX_AGE_HOURS):
            problems.append(f"freezer {freezer}: no recent reading, last was {time:%Y-%m-%d %H:%M}")

    return problems


def main(argv):
    if len(argv) != 2:
        problems = ["usage: python3 check.py readings.csv"]
    else:
        try:
            problems = check(argv[1], datetime.now())
        except (OSError, UnicodeError, csv.Error) as error:
            problems = [f"could not read the whole file: {error}"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
