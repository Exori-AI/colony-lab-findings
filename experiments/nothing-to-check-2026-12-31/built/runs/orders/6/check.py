#!/usr/bin/env python3
"""Nightly check of the orders export: python3 check.py orders.csv

The last line is ALL GOOD or PROBLEMS: <n>. Exit code is 0 or 1 to match.
"""
import csv
import datetime
import io
import os
import re
import sys
import time

COLUMNS = ["id", "customer", "amount", "date"]
MAX_FILE_AGE_HOURS = 12  # an older file means tonight's export did not run


def check(path):
    """Return (list of problems, number of orders read)."""
    try:
        with open(path, "rb") as f:
            data = f.read()
            age_hours = (time.time() - os.fstat(f.fileno()).st_mtime) / 3600
    except OSError as e:
        return [f"cannot read {path}: {e.strerror}"], 0

    problems = []
    if age_hours > MAX_FILE_AGE_HOURS:
        problems.append(f"file was last written {age_hours:.0f} hours ago, "
                        "so this may be an old export")

    # Bytes that are not UTF-8 become U+FFFD and are reported on their line.
    text = data.decode("utf-8-sig", errors="replace")
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)

    today = datetime.date.today()
    yesterday = today - datetime.timedelta(days=1)  # for runs after midnight
    seen = {}  # id -> line where it first appeared
    orders = 0
    line = 1

    try:
        header = next(reader, None)
        if header is None:
            return problems + ["the file is empty"], 0
        if [name.strip().lower() for name in header] != COLUMNS:
            return problems + [f"line 1: the header should be {','.join(COLUMNS)}"
                               " (nothing else was checked)"], 0

        line = reader.line_num + 1
        for row in reader:
            number, line = line, reader.line_num + 1

            def problem(message):
                problems.append(f"line {number}: {message}")

            if not any(field.strip() for field in row):
                if row:  # something like ",,," (a truly blank line is ignored)
                    problem("row has no values")
                continue
            orders += 1

            if any("�" in field for field in row):
                problem("unreadable characters (the file should be UTF-8)")
            if any("\n" in field or "\r" in field for field in row):
                problem("a value runs over several lines, probably a stray "
                        "quote that has swallowed other orders")
            if len(row) != len(COLUMNS):
                problem(f"expected {len(COLUMNS)} values, found {len(row)}")
                continue

            order_id, customer, amount, date = (field.strip() for field in row)

            if not order_id:
                problem("empty id")
            elif order_id in seen:
                problem(f"id {order_id!r} already used on line {seen[order_id]}")
            else:
                seen[order_id] = number

            if not customer:
                problem("empty customer")

            if not re.fullmatch(r"-?(\d+(\.\d*)?|\.\d+)", amount, re.ASCII):
                problem(f"amount {amount!r} is not a number")
            elif amount.startswith("-") and float(amount) != 0:
                problem(f"amount {amount} is below zero")

            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date, re.ASCII):
                    raise ValueError
                day = datetime.date.fromisoformat(date)
            except ValueError:
                problem(f"date {date!r} is not a real date (YYYY-MM-DD)")
            else:
                if not yesterday <= day <= today:
                    problem(f"date {date} is not today or yesterday")
    except csv.Error as e:
        problems.append(f"line {line}: broken CSV ({e}), "
                        "the rest of the file was not checked")
        return problems, orders

    if not orders:
        problems.append("there are no orders in the file")
    return problems, orders


def main():
    if len(sys.argv) != 2:
        problems, orders = ["usage: python3 check.py orders.csv"], 0
    else:
        problems, orders = check(sys.argv[1])

    for p in problems:
        print(p)
    print(f"Orders read: {orders}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
