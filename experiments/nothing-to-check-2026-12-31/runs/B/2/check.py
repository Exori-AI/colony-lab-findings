#!/usr/bin/env python3
"""Check an orders CSV file.  Usage: python3 check.py orders.csv"""

import csv
import datetime
import re
import sys

COLUMNS = ["id", "customer", "amount", "date"]


def check(path):
    """Return (list of problems, number of order rows read)."""
    problems = []
    orders = 0
    first_seen = {}  # id -> line number where it first appeared
    line = 1         # line where the current row starts

    try:
        # utf-8-sig also accepts the invisible mark Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)

            header = next(reader, None)
            if header is None:
                return ["The file is empty"], 0
            if [name.strip().lower() for name in header] != COLUMNS:
                return ["Line 1: the header should be " + ",".join(COLUMNS)], 0

            line = reader.line_num + 1
            for row in reader:
                if any(value.strip() for value in row):  # skip blank lines
                    orders += 1
                    for problem in check_row(row, line, first_seen):
                        problems.append(f"Line {line}: {problem}")
                line = reader.line_num + 1

    except OSError as e:
        problems.append(f"Cannot read {path}: {e.strerror}")
    except UnicodeDecodeError:
        problems.append("The file is not UTF-8 text, so it was not fully checked")
    except csv.Error as e:
        problems.append(f"Line {line}: broken CSV ({e}), nothing after this was checked")

    return problems, orders


def check_row(row, line, first_seen):
    """Return the problems found in one row."""
    if len(row) != len(COLUMNS):
        return [f"expected {len(COLUMNS)} values, found {len(row)}"]

    order_id, customer, amount, date = (value.strip() for value in row)
    problems = []

    if not order_id:
        problems.append("empty id")
    elif order_id in first_seen:
        problems.append(f"id {order_id} already used on line {first_seen[order_id]}")
    else:
        first_seen[order_id] = line

    if not customer:
        problems.append("empty customer")

    # Plain numbers only: float() alone would also accept "nan" and "inf"
    if not re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", amount):
        problems.append(f"amount {amount!r} is not a number")
    elif float(amount) < 0:
        problems.append(f"amount {amount} is below zero")

    if not is_real_date(date):
        problems.append(f"date {date!r} is not a real date (YYYY-MM-DD)")

    return problems


def is_real_date(text):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:  # for example 2026-02-30
        return False
    return True


def main():
    if len(sys.argv) != 2:
        problems, orders = ["Usage: python3 check.py orders.csv"], 0
    else:
        problems, orders = check(sys.argv[1])

    for problem in problems:
        print(problem)
    print(f"Orders read: {orders}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
