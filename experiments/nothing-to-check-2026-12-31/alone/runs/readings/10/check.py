"""Check freezer readings: python3 check.py readings.csv"""
import csv
import math
import sys
from datetime import datetime, timedelta

WARMEST_OK = -18.0                  # warmer than this is a problem
COLDEST_BELIEVABLE = -100.0         # colder than this is a sensor fault (e.g. -999)
MAX_SILENCE = timedelta(hours=24)   # longest a freezer may go without a reading
CLOCK_SLACK = timedelta(days=1)     # further ahead of this computer is "in the future"


def check(path, now):
    """Return a list of (line number, message). Line 0 means the whole file."""
    problems = []
    seen = {}  # freezer -> {time: line number}
    rows = 0
    line = 1
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, [])
            if [h.strip().lower() for h in header] != ["time", "freezer", "celsius"]:
                return [(1, "first line must be time,freezer,celsius (nothing else checked)")]

            while True:
                line = reader.line_num + 1
                row = next(reader, None)
                if row is None:
                    break
                if not any(cell.strip() for cell in row):
                    continue  # blank line
                rows += 1
                if reader.line_num != line:
                    problems.append((line, f"stray quote joins lines {line} to {reader.line_num}"))
                    continue
                if len(row) != 3:
                    # also catches a decimal comma: -20,5 is read as two columns
                    problems.append((line, f"expected 3 columns, found {len(row)}: {','.join(row)}"))
                    continue
                when_text, freezer, temp_text = (cell.strip() for cell in row)

                if not freezer:
                    problems.append((line, "freezer name is empty"))

                try:
                    temp = float(temp_text)
                except ValueError:
                    temp = math.nan
                if not math.isfinite(temp) or "_" in temp_text:
                    problems.append((line, f"temperature is not a number: {temp_text!r}"))
                elif temp > WARMEST_OK:
                    problems.append((line, f"freezer {freezer or '?'} too warm: {temp_text}"))
                elif temp < COLDEST_BELIEVABLE:
                    problems.append((line, f"impossibly cold, check the sensor: {temp_text}"))

                try:
                    when = datetime.strptime(when_text, "%Y-%m-%d %H:%M")
                except ValueError:
                    problems.append((line, f"not a real time (YYYY-MM-DD HH:MM): {when_text!r}"))
                    continue
                if when > now + CLOCK_SLACK:
                    problems.append((line, f"time is in the future: {when_text}"))
                    continue
                if not freezer:
                    continue
                times = seen.setdefault(freezer, {})
                if when in times:
                    problems.append((line, f"freezer {freezer} already has a reading "
                                           f"for {when_text} on line {times[when]}"))
                else:
                    times[when] = line
    except (OSError, UnicodeError, csv.Error) as error:
        where = 0 if isinstance(error, (OSError, UnicodeError)) else line
        return problems + [(where, f"cannot read the file, stopped here: {error}")]

    if not rows:
        problems.append((0, "the file has no readings"))

    for freezer, times in seen.items():
        ordered = sorted(times)
        for before, after in zip(ordered, ordered[1:]):
            if after - before > MAX_SILENCE:
                problems.append((times[after], f"freezer {freezer} has no readings between "
                                               f"{before:%Y-%m-%d %H:%M} and {after:%Y-%m-%d %H:%M}"))
        last = ordered[-1]
        if now - last > MAX_SILENCE:
            problems.append((times[last], f"freezer {freezer} has nothing newer than "
                                          f"{last:%Y-%m-%d %H:%M}"))

    return sorted(problems, key=lambda p: p[0])


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py readings.csv")
        print("PROBLEMS: 1")
        return 1
    problems = check(sys.argv[1], datetime.now())
    for line, message in problems:
        print(f"line {line}: {message}" if line else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
