#!/usr/bin/env python3
"""Nightly check of the exported orders: python3 check.py orders.csv

The last line is ALL GOOD or PROBLEMS: <n>. Exit status is 0 or 1 to match.
"""

import csv
import io
import os
import re
import sys
import time
from datetime import date, timedelta

COLUMNS = ["id", "customer", "amount", "date"]
MAX_AGE_HOURS = 12  # an older file is probably a left-over from an earlier night

NUMBER = re.compile(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)")
ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def check(path):
    """Return a list of problem descriptions; an empty list means all good."""
    try:
        with open(path, "rb") as f:
            data = f.read()
            age_hours = (time.time() - os.fstat(f.fileno()).st_mtime) / 3600
    except OSError as e:
        return [f"cannot read {path}: {e.strerror}"]

    problems = []
    if age_hours > MAX_AGE_HOURS:
        problems.append(
            f"file was last written {age_hours:.0f} hours ago: did tonight's export run?"
        )

    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as e:
        line = data[: e.start].count(b"\n") + 1
        return problems + [f"line {line}: not valid UTF-8 text, rest of file not checked"]

    # strict=True makes an unclosed quote an error instead of swallowing later lines
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    today = date.today()
    first_seen = {}
    orders = 0
    line = 1
    try:
        header = next(reader, None)
        if header is None:
            return problems + ["file is empty"]
        if [name.strip().lower() for name in header] != COLUMNS:
            return problems + [
                f"line 1: header should be {','.join(COLUMNS)}, rest of file not checked"
            ]

        line = reader.line_num + 1  # the line where the next record starts
        for row in reader:
            if row:  # skip blank lines
                orders += 1
                problems += [f"line {line}: {p}" for p in check_row(row, line, first_seen, today)]
            line = reader.line_num + 1
    except csv.Error as e:
        return problems + [f"line {line}: broken CSV ({e}), rest of file not checked"]

    if orders == 0:
        problems.append("no orders in the file")
    return problems


def check_row(row, line, first_seen, today):
    if len(row) != len(COLUMNS):
        # e.g. 24,90 or an unquoted comma in a name: the columns have shifted
        return [f"expected {len(COLUMNS)} columns, found {len(row)}: {','.join(row)!r}"]

    order_id, customer, amount, day = (value.strip() for value in row)
    found = []

    if not order_id:
        found.append("empty id")
    elif order_id in first_seen:
        found.append(f"id {order_id} already used on line {first_seen[order_id]}")
    else:
        first_seen[order_id] = line

    if not customer:
        found.append("empty customer")

    if not NUMBER.fullmatch(amount):
        found.append(f"amount {amount!r} is not a number")
    elif float(amount) < 0:
        found.append(f"amount {amount} is below zero")

    try:
        if not ISO_DATE.fullmatch(day):
            raise ValueError
        ordered = date.fromisoformat(day)
    except ValueError:
        found.append(f"date {day!r} is not a real date (YYYY-MM-DD)")
    else:
        # yesterday is allowed because the run may happen just after midnight
        if not today - timedelta(days=1) <= ordered <= today:
            found.append(f"date {day} is not today or yesterday")

    return found


def main():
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
