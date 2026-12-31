"""Check freezer temperature readings.  Usage: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime, timedelta

WARMEST = -18.0                    # warmer than this is a problem
COLDEST = -100.0                   # colder than this is a typo or a broken sensor
MAX_SILENCE = timedelta(hours=24)  # how far a freezer may lag behind the newest reading
COLUMNS = ["time", "freezer", "celsius"]


def check(path):
    """Return a list of (line number, message). Line 0 means the whole file."""
    problems = []
    seen = {}    # (freezer, time) -> line where it first appeared
    latest = {}  # freezer -> (newest time, its line)
    rows = 0
    now = datetime.now()

    # utf-8-sig drops the invisible mark Excel puts at the start of a file
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f, strict=True)
        header = next(reader, None)
        if header is None:
            return [(0, "the file is empty")]
        if [name.strip().lower() for name in header] != COLUMNS:
            return [(1, f"first line should be {','.join(COLUMNS)}, not {','.join(header)!r}")]

        end = reader.line_num
        for row in reader:
            line, end = end + 1, reader.line_num
            if not any(cell.strip() for cell in row):
                continue  # blank line
            rows += 1
            if len(row) != 3:
                problems.append((line, f"expected 3 columns, found {len(row)}: {','.join(row)!r}"))
                continue
            time_text, freezer, temp_text = (cell.strip() for cell in row)

            if not freezer:
                problems.append((line, "freezer name is empty"))

            try:
                temp = float(temp_text)
            except ValueError:
                temp = math.nan
            if not math.isfinite(temp):  # also catches "nan" and "inf"
                problems.append((line, f"temperature is not a number: {temp_text!r}"))
            elif temp > WARMEST:
                problems.append((line, f"freezer {freezer or '?'} too warm: {temp_text} C"))
            elif temp < COLDEST:
                problems.append((line, f"temperature impossibly cold: {temp_text} C"))

            try:
                time = datetime.strptime(time_text, "%Y-%m-%d %H:%M")
            except ValueError:
                problems.append((line, f"not a real time: {time_text!r}"))
                continue
            if time > now:
                problems.append((line, f"time is in the future: {time_text}"))
                continue

            if freezer:
                if (freezer, time) in seen:
                    problems.append((line, f"freezer {freezer} already has a reading for "
                                           f"{time_text} on line {seen[freezer, time]}"))
                seen.setdefault((freezer, time), line)
                if freezer not in latest or time > latest[freezer][0]:
                    latest[freezer] = (time, line)

    if rows == 0:
        problems.append((0, "no readings in the file"))

    if latest:
        newest = max(time for time, _ in latest.values())
        for freezer, (time, line) in latest.items():
            if newest - time > MAX_SILENCE:
                problems.append((line, f"freezer {freezer} has no readings after "
                                       f"{time:%Y-%m-%d %H:%M}, but the file runs to "
                                       f"{newest:%Y-%m-%d %H:%M}"))

    return sorted(problems, key=lambda p: p[0])


def main():
    if len(sys.argv) != 2:
        problems = [(0, "usage: python3 check.py readings.csv")]
    else:
        try:
            problems = check(sys.argv[1])
        except (OSError, UnicodeError, csv.Error) as error:
            problems = [(0, f"could not read the file: {error}")]

    for line, message in problems:
        print(f"line {line}: {message}" if line else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
