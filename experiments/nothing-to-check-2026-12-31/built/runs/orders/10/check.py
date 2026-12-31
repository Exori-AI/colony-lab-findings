#!/usr/bin/env python3
"""Check the nightly orders export.  Usage: python3 check.py orders.csv

The last line printed is always ALL GOOD or PROBLEMS: n.
Exit code is 0 for ALL GOOD, 1 otherwise.
"""
import csv
import os
import re
import sys
import time
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]
MAX_AGE_HOURS = 12  # an older file means tonight's export probably did not run


def check(path):
    """Return a list of problems found in the file."""
    problems = []
    seen = {}  # id -> line where it first appeared
    orders = 0
    today = date.today()

    try:
        age = (time.time() - os.path.getmtime(path)) / 3600
        if age > MAX_AGE_HOURS:
            problems.append(f"file is {age:.0f} hours old - did tonight's export run?")

        # utf-8-sig drops the invisible mark some programs put at the start
        with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
            reader = csv.reader(f, strict=True)
            end = 0
            for row in reader:
                line, end = end + 1, reader.line_num
                fields = [value.strip() for value in row]
                if not any(fields) and len(fields) < 2:
                    continue  # blank line
                if line == 1 and fields[0].lower() == "id":
                    if [name.lower() for name in fields] != COLUMNS:
                        problems.append(f"line 1: columns should be {','.join(COLUMNS)}")
                        break  # every row would be read wrongly
                    continue

                orders += 1

                def bad(message):
                    problems.append(f"line {line}: {message}")

                if end > line:
                    bad(f"row runs on to line {end} - stray quote mark?")
                if any("�" in value for value in fields):
                    bad("unreadable characters (file is not UTF-8?)")
                if len(fields) != len(COLUMNS):
                    bad(f"has {len(fields)} fields, expected {len(COLUMNS)}")
                    continue

                order_id, customer, amount, day = fields

                if not order_id:
                    bad("empty id")
                elif order_id in seen:
                    bad(f"id {order_id} already used on line {seen[order_id]}")
                else:
                    seen[order_id] = line

                if not customer:
                    bad("empty customer")

                # float() alone would accept "nan", "inf" and "1_000"
                if not re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", amount):
                    bad(f"amount {amount!r} is not a number")
                elif float(amount) < 0:
                    bad(f"amount {amount} is below zero")

                try:
                    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
                        raise ValueError
                    if date.fromisoformat(day) > today:
                        bad(f"date {day} is in the future")
                except ValueError:
                    bad(f"date {day!r} is not a real date (YYYY-MM-DD)")

        if orders == 0 and not any(p.startswith("line 1:") for p in problems):
            problems.append("no orders in the file")
    except OSError as error:
        problems.append(f"cannot read {path}: {error.strerror}")
    except csv.Error as error:
        problems.append(f"line {reader.line_num}: broken CSV ({error}), rest of file not checked")

    return problems


def main():
    # never crash while printing an odd character, whatever the terminal or log uses
    sys.stdout.reconfigure(errors="backslashreplace")
    if len(sys.argv) == 2:
        problems = check(sys.argv[1])
    else:
        problems = ["usage: python3 check.py orders.csv"]
    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
