#!/usr/bin/env python3
"""Check the nightly orders export.  Usage: python3 check.py orders.csv

Exit code is 0 for ALL GOOD and 1 for any problem.
"""
import csv
import os
import re
import sys
import time
from datetime import date, timedelta

COLUMNS = ["id", "customer", "amount", "date"]
MAX_FILE_AGE_HOURS = 12  # an older file means tonight's export did not happen
MAX_DAYS_OLD = 1         # 1 = orders dated today or yesterday (run after midnight)


def check(path):
    """Return a list of problem messages."""
    problems = []
    today = date.today()
    first_seen = {}  # id -> line number
    orders = 0

    # utf-8-sig drops the invisible mark Excel puts at the start of a file.
    # errors="replace" lets a badly encoded name be reported with its line.
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
        age = (time.time() - os.fstat(f.fileno()).st_mtime) / 3600
        if age > MAX_FILE_AGE_HOURS:
            problems.append(f"file: last written {age:.0f} hours ago, "
                            "is this an old export?")

        reader = csv.reader(f, strict=True)
        line = 1  # line where the current row starts
        try:
            header = next(reader, None)
            if header is None:
                return problems + ["file: it is empty"]
            if [h.strip().lower() for h in header] != COLUMNS:
                return problems + [f"line 1: columns should be {','.join(COLUMNS)}"
                                   f" but are {ascii(','.join(header))}"]

            line = reader.line_num + 1
            for row in reader:
                here, line = line, reader.line_num + 1
                if not any(v.strip() for v in row) and len(row) <= 1:
                    continue  # blank line
                orders += 1

                def bad(message):
                    problems.append(f"line {here}: {message}")

                if any("\n" in v or "\r" in v for v in row):
                    bad("a value runs over several lines (stray quote?), "
                        "so orders may be hidden inside it")
                if len(row) != len(COLUMNS):
                    bad(f"has {len(row)} values instead of {len(COLUMNS)} "
                        "(comma in a name or amount, or a cut-off line?)")
                    continue

                order_id, customer, amount, day = (v.strip() for v in row)

                if not order_id:
                    bad("empty id")
                elif order_id in first_seen:
                    bad(f"id {ascii(order_id)} already used on line "
                        f"{first_seen[order_id]}")
                else:
                    first_seen[order_id] = here

                if not customer:
                    bad("empty customer")
                elif "�" in customer:
                    bad("customer name has unreadable characters "
                        "(file is not saved as UTF-8)")

                # Not float() alone: it also accepts "nan", "inf" and "1_000".
                if not re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", amount):
                    bad(f"amount {ascii(amount)} is not a number")
                elif float(amount) < 0:
                    bad(f"amount {amount} is below zero")

                try:
                    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
                        raise ValueError
                    when = date.fromisoformat(day)
                except ValueError:
                    bad(f"date {ascii(day)} is not a real date (YYYY-MM-DD)")
                else:
                    if when > today:
                        bad(f"date {day} is in the future")
                    elif when < today - timedelta(days=MAX_DAYS_OLD):
                        bad(f"date {day} is too old for today's export")
        except csv.Error as e:
            return problems + [f"line {line}: cannot read the file from here on "
                               f"({e})"]

    if orders == 0:
        problems.append("file: no orders in it")
    return problems


def main():
    if len(sys.argv) != 2:
        problems = ["usage: python3 check.py orders.csv"]
    else:
        try:
            problems = check(sys.argv[1])
        except OSError as e:
            problems = [f"file: cannot open it ({e})"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
