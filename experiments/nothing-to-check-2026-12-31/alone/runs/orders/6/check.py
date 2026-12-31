#!/usr/bin/env python3
"""Check an orders CSV. Usage: python3 check.py orders.csv"""

import csv
import io
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def find_problems(path):
    """Return a list of problem descriptions for the file at path."""
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as e:
        return [f"cannot read {path}: {e.strerror}"]

    try:
        text = data.decode("utf-8-sig")  # -sig drops the marker Excel adds
    except UnicodeDecodeError as e:
        line = data[: e.start].count(b"\n") + 1
        return [f"line {line}: not UTF-8 text, nothing was checked "
                "(save the file as 'CSV UTF-8')"]

    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    problems = []
    first_seen = {}  # id -> line where it first appeared
    orders = 0
    line = 1

    try:
        header = next(reader, None)
        if header is None:
            return ["the file is empty"]
        if [name.strip().lower() for name in header] != COLUMNS:
            return [f"line 1: header should be {','.join(COLUMNS)} but is "
                    f"{','.join(header)!r}, nothing else was checked"]

        while True:
            line = reader.line_num + 1  # where the next row starts
            row = next(reader, None)
            if row is None:
                break
            if not any(field.strip() for field in row) and len(row) <= 1:
                continue  # blank line
            orders += 1

            def report(message):
                problems.append(f"line {line}: {message}")

            if reader.line_num > line:
                report(f"row runs on to line {reader.line_num} "
                       "(look for a stray quote)")

            order_id = row[0].strip()
            if not order_id:
                report("empty id")
            elif order_id in first_seen:
                report(f"id {order_id} already used on line "
                       f"{first_seen[order_id]}")
            else:
                first_seen[order_id] = line

            if len(row) != len(COLUMNS):
                # The fields may have shifted, so don't judge them one by one.
                report(f"expected 4 columns, found {len(row)} "
                       "(a comma inside a name or amount?)")
                continue

            _, customer, amount, day = (field.strip() for field in row)

            if not customer:
                report("empty customer")

            # float() alone would accept "nan", "inf" and "1_000".
            if not re.fullmatch(r"-?(\d+(\.\d*)?|\.\d+)", amount, re.ASCII):
                report(f"amount {amount!r} is not a number")
            elif float(amount) < 0:
                report(f"amount {amount} is below zero")

            # fromisoformat() alone would also accept "20261230".
            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day, re.ASCII):
                    raise ValueError
                parsed = date.fromisoformat(day)
            except ValueError:
                report(f"date {day!r} is not a real date (use YYYY-MM-DD)")
            else:
                if parsed > date.today():
                    report(f"date {day} is in the future")
    except csv.Error as e:
        problems.append(f"line {line}: broken CSV ({e}), "
                        "the rest of the file was not checked")
        return problems

    if not orders:
        problems.append("the file has a header but no orders")
    return problems


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py orders.csv")
        return 2
    problems = find_problems(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
