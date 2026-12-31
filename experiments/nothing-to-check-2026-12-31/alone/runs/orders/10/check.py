#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date). Usage: python3 check.py orders.csv"""

import csv
import io
import re
import sys
from datetime import date
from decimal import Decimal

COLUMNS = ["id", "customer", "amount", "date"]


def find_problems(path):
    """Return a list of problem messages; an empty list means the file is fine."""
    try:
        with open(path, "rb") as f:
            text = f.read().decode("utf-8-sig")  # -sig drops Excel's hidden BOM
    except OSError as e:
        return [f"cannot open {path}: {e.strerror}"]
    except UnicodeDecodeError as e:
        line = e.object[: e.start].count(b"\n") + 1
        return [f"line {line}: not UTF-8 text, nothing checked (save as 'CSV UTF-8')"]

    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    problems = []
    first_seen = {}  # id -> line where it first appeared
    orders = 0
    today = date.today()
    line = 1  # line on which the current record starts

    try:
        header = next(reader, None)
        if header is None:
            return ["line 1: the file is empty"]
        if [name.strip().lower() for name in header] != COLUMNS:
            return [f"line 1: header should be {','.join(COLUMNS)}, rows not checked"]

        line = reader.line_num + 1
        for row in reader:
            start, line = line, reader.line_num + 1

            def report(message):
                problems.append(f"line {start}: {message}")

            if not any(field.strip() for field in row) and len(row) <= 1:
                continue  # blank line
            orders += 1

            if any("\n" in field or "\r" in field for field in row):
                report("a field runs over several lines (stray quote?)")
            if len(row) != len(COLUMNS):
                report(f"expected 4 columns, found {len(row)} (comma inside a value?)")
                continue

            order_id, customer, amount, day = (field.strip() for field in row)

            if not order_id:
                report("empty id")
            elif order_id in first_seen:
                report(f"id {order_id!r} already used on line {first_seen[order_id]}")
            else:
                first_seen[order_id] = start

            if not customer:
                report("empty customer")

            # Plain digits only: float() would also accept nan, inf, 1e3 and 1_000.
            if not re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", amount):
                report(f"amount {amount!r} is not a number")
            elif Decimal(amount) < 0:
                report(f"amount {amount} is below zero")
            elif len(amount.partition(".")[2]) > 2:
                report(f"amount {amount} has more than 2 decimals")

            if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
                report(f"date {day!r} is not in YYYY-MM-DD form")
            else:
                try:
                    parsed = date.fromisoformat(day)
                except ValueError:
                    report(f"date {day} does not exist")
                else:
                    if parsed > today:
                        report(f"date {day} is in the future")
    except csv.Error as e:
        problems.append(f"line {line}: broken CSV ({e}), rest of file not checked")
        return problems

    if not orders:
        problems.append("line 1: header only, there are no orders")
    return problems


def main():
    if len(sys.argv) == 2:
        problems = find_problems(sys.argv[1])
    else:
        problems = ["usage: python3 check.py orders.csv"]
    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")  # odd characters can't crash it
    sys.exit(main())
