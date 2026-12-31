#!/usr/bin/env python3
"""Nightly check of the orders export.  Usage: python3 check.py orders.csv

The last line printed is ALL GOOD or PROBLEMS: <n>.
Exit code: 0 if all good, 1 if there are problems.
"""
import csv
import os
import re
import sys
import time
from datetime import date, timedelta

COLUMNS = ["id", "customer", "amount", "date"]
MAX_AGE_HOURS = 12  # an older file means tonight's export probably did not run


def check(path, problems):
    """Append one message to problems for everything wrong with the file."""
    today = date.today()
    recent = {today, today - timedelta(days=1)}  # the run may cross midnight
    seen = {}  # id -> line where it first appeared
    orders = 0

    # utf-8-sig drops the invisible mark some programs put at the start.
    # Bad bytes become U+FFFD so the row can be reported by line number.
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
        age = (time.time() - os.path.getmtime(path)) / 3600
        if age > MAX_AGE_HOURS:
            problems.append(f"file: last written {age:.0f} hours ago, is this tonight's export?")

        reader = csv.reader(f, strict=True)
        try:
            header = next(reader, None)
            if header is None:
                problems.append("file: it is empty")
                return
            if [h.strip().lower() for h in header] != COLUMNS:
                problems.append(f"line 1: header should be {','.join(COLUMNS)}, got {','.join(header)!r}")
                return

            end = reader.line_num
            for row in reader:
                line, end = end + 1, reader.line_num  # line where this row starts
                if not any(field.strip() for field in row):
                    if row:  # ",,," is a broken row; a truly blank line is harmless
                        problems.append(f"line {line}: row with all fields empty")
                    continue
                orders += 1

                if any("�" in field for field in row):
                    problems.append(f"line {line}: unreadable characters (file is not UTF-8)")
                if len(row) != len(COLUMNS):
                    problems.append(f"line {line}: {len(row)} fields instead of {len(COLUMNS)}")
                    continue  # the columns cannot be trusted
                order_id, customer, amount, day = (field.strip() for field in row)

                if not order_id:
                    problems.append(f"line {line}: empty id")
                elif order_id in seen:
                    problems.append(f"line {line}: id {order_id!r} already used on line {seen[order_id]}")
                else:
                    seen[order_id] = line

                if not customer:
                    problems.append(f"line {line}: empty customer")

                # Not float(): it would accept "nan", "inf" and "1_000".
                if not re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", amount):
                    problems.append(f"line {line}: amount {amount!r} is not a number")
                elif float(amount) < 0:
                    problems.append(f"line {line}: amount {amount} is below zero")

                try:
                    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
                        raise ValueError
                    parsed = date.fromisoformat(day)
                except ValueError:
                    problems.append(f"line {line}: date {day!r} is not a real date (YYYY-MM-DD)")
                else:
                    if parsed not in recent:
                        problems.append(f"line {line}: date {day} is not today or yesterday")
        except csv.Error as e:
            problems.append(f"line {reader.line_num}: broken CSV ({e}), rest of file not checked")
            return

    if not orders:
        problems.append("file: no orders in it")


def main():
    sys.stdout.reconfigure(errors="replace")
    problems = []
    if len(sys.argv) != 2:
        problems.append("usage: python3 check.py orders.csv")
    else:
        try:
            check(sys.argv[1], problems)
        except Exception as e:  # whatever happens, still end with a verdict
            problems.append(f"file: could not check it: {e}")

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
