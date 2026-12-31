#!/usr/bin/env python3
"""Nightly check of the shop's order export.

Usage: python3 check.py orders.csv
Exit code: 0 for ALL GOOD, 1 for problems.
"""
import csv
import io
import re
import sys
from datetime import date, datetime, timedelta

HEADER = ["id", "customer", "amount", "date"]
AMOUNT = re.compile(r"[+-]?(\d+(\.\d*)?|\.\d+)", re.ASCII)
DATE = re.compile(r"\d{4}-\d{2}-\d{2}", re.ASCII)


def check(path, now):
    """Return a list of problem messages for the file at path."""
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError as e:
        return [f"cannot read {ascii(path)}: {e.strerror}"]

    try:
        text = raw.decode("utf-8-sig")  # -sig drops the mark Excel adds
    except UnicodeDecodeError as e:
        line = e.object[: e.start].count(b"\n") + 1
        return [f"line {line}: not UTF-8 text, the rest of the file was not checked"]

    problems = []
    seen = {}  # id -> line where it first appeared
    dates = []
    orders = 0
    today = now.date()
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    line = 1

    try:
        header = next(reader, None)
        if header is None:
            return ["the file is empty"]
        if [h.strip().lower() for h in header] != HEADER:
            return [f"line 1: header must be {','.join(HEADER)}, got {ascii(','.join(header))}"]

        while True:
            line = reader.line_num + 1  # line where the next record starts
            row = next(reader, None)
            if row is None:
                break
            if not any(field.strip() for field in row) and len(row) <= 1:
                continue  # blank line
            orders += 1
            where = f"line {line}"

            if any("\n" in field or "\r" in field for field in row):
                problems.append(f"{where}: a field runs over several lines (stray quote?)")
            if len(row) != len(HEADER):
                hint = " (comma in a name or amount?)" if len(row) > len(HEADER) else " (cut off?)"
                problems.append(f"{where}: {len(row)} columns instead of 4{hint}")
                continue

            order_id, customer, amount, day = (field.strip() for field in row)

            if not order_id:
                problems.append(f"{where}: empty id")
            elif order_id in seen:
                problems.append(f"{where}: id {ascii(order_id)} already used on line {seen[order_id]}")
            else:
                seen[order_id] = line

            if not customer:
                problems.append(f"{where}: empty customer")

            if not AMOUNT.fullmatch(amount):
                problems.append(f"{where}: amount {ascii(amount)} is not a number")
            elif float(amount) < 0:
                problems.append(f"{where}: amount {ascii(amount)} is below zero")

            try:
                if not DATE.fullmatch(day):
                    raise ValueError
                parsed = date.fromisoformat(day)
            except ValueError:
                problems.append(f"{where}: date {ascii(day)} is not a real date (YYYY-MM-DD)")
            else:
                if parsed > today:
                    problems.append(f"{where}: date {day} is in the future")
                else:
                    dates.append(parsed)
    except csv.Error as e:
        problems.append(f"line {line}: broken CSV ({e}), the rest of the file was not checked")
        return problems

    if not orders:
        problems.append("no orders in the file, only the header")

    # An export that failed can leave an old file behind. A run before noon
    # still counts as the previous day's night.
    expected = (now - timedelta(hours=12)).date()
    if dates and max(dates) < expected:
        problems.append(
            f"old file? newest order is {max(dates)}, expected {expected} or later"
        )

    return problems


def main(argv):
    if len(argv) != 2:
        problems = ["usage: python3 check.py orders.csv"]
    else:
        problems = check(argv[1], datetime.now())

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
