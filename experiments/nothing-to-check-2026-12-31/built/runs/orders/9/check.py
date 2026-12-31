#!/usr/bin/env python3
"""Check the nightly orders export. Usage: python3 check.py orders.csv

The last line printed is ALL GOOD or PROBLEMS: <n>.
Exit status is 0 when all is good and 1 otherwise.
"""
import csv
import os
import re
import sys
import time
from datetime import date, timedelta

COLUMNS = ["id", "customer", "amount", "date"]
MAX_AGE_HOURS = 12  # an older file means tonight's export probably did not run

AMOUNT = re.compile(r"-?(\d+(\.\d+)?|\.\d+)", re.ASCII)
DATE = re.compile(r"(\d{4})-(\d{2})-(\d{2})", re.ASCII)


def parse_date(text):
    match = DATE.fullmatch(text)
    if not match:
        return None
    try:
        return date(*map(int, match.groups()))
    except ValueError:  # e.g. 2026-02-30
        return None


def check(path):
    """Return a list of problem messages for the file at path."""
    problems = []
    seen_ids = {}  # id -> line where it first appeared
    newest = None
    orders = 0
    today = date.today()
    line = 1  # line on which the row being read starts

    try:
        # utf-8-sig also accepts the invisible mark Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig") as f:
            age = (time.time() - os.fstat(f.fileno()).st_mtime) / 3600
            if age > MAX_AGE_HOURS:
                problems.append(f"file: last written {age:.0f} hours ago, "
                                "did tonight's export run?")

            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                return problems + ["file: it is empty"]
            if [name.strip().lower() for name in header] != COLUMNS:
                return problems + [f"line 1: the columns should be "
                                   f"{','.join(COLUMNS)} but are {','.join(header)}"]

            line = reader.line_num + 1
            for row in reader:
                start, line = line, reader.line_num + 1
                if not any(field.strip() for field in row):
                    if row:  # a row of bare commas; truly blank lines are fine
                        problems.append(f"line {start}: every field is empty")
                    continue
                orders += 1
                if len(row) != len(COLUMNS):
                    problems.append(f"line {start}: {len(row)} fields instead of "
                                    f"{len(COLUMNS)} (cut off, or a stray comma?)")
                    continue

                order_id, customer, amount, day = (field.strip() for field in row)

                if not order_id:
                    problems.append(f"line {start}: empty id")
                elif order_id in seen_ids:
                    problems.append(f"line {start}: id {order_id} already used "
                                    f"on line {seen_ids[order_id]}")
                else:
                    seen_ids[order_id] = start

                if not customer:
                    problems.append(f"line {start}: empty customer")

                if not AMOUNT.fullmatch(amount):
                    problems.append(f"line {start}: amount {amount!r} is not a number")
                elif float(amount) < 0:
                    problems.append(f"line {start}: amount {amount} is below zero")

                parsed = parse_date(day)
                if parsed is None:
                    problems.append(f"line {start}: {day!r} is not a real date "
                                    "(expected YYYY-MM-DD)")
                elif parsed > today:
                    problems.append(f"line {start}: date {day} is in the future")
                elif newest is None or parsed > newest:
                    newest = parsed
    except OSError as error:
        return problems + [f"file: cannot read {path}: {error.strerror}"]
    except UnicodeDecodeError:
        return problems + ["file: not UTF-8 text, so it was not fully checked"]
    except csv.Error as error:
        return problems + [f"line {line}: broken CSV ({error}), "
                           "nothing after this was checked"]

    if orders == 0:
        problems.append("file: it has no orders")
    # yesterday is allowed, in case the run happens just after midnight
    if newest is not None and newest < today - timedelta(days=1):
        problems.append(f"file: the newest order is from {newest}, "
                        "is this an old export?")
    return problems


def main():
    # never crash just because the terminal or log cannot show a character
    sys.stdout.reconfigure(errors="backslashreplace")

    if len(sys.argv) != 2:
        problems = ["usage: python3 check.py orders.csv"]
    else:
        problems = check(sys.argv[1])

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
