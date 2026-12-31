#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date). Usage: python3 check.py orders.csv"""

import csv
import io
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check(path):
    """Return a list of problems; an empty list means the file is fine."""
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError as e:
        return [f"cannot read {path}: {e.strerror}"]

    try:
        text = raw.decode("utf-8-sig")  # -sig drops the mark Excel puts first
    except UnicodeDecodeError as e:
        line = len(raw[: e.start + 1].splitlines())
        return [f"line {line}: not UTF-8 text (save as 'CSV UTF-8'); nothing else checked"]

    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    problems = []
    first_seen = {}  # id -> line where it first appeared
    orders = 0
    line = 1  # line where the current row starts

    try:
        header = next(reader, None)
        if header is None:
            return ["file is empty"]
        if [name.strip().lower() for name in header] != COLUMNS:
            return [f"line 1: header should be {','.join(COLUMNS)}; rows not checked"]

        line = reader.line_num + 1
        for row in reader:
            def problem(message):
                problems.append(f"line {line}: {message}")

            if not row:  # blank line
                line = reader.line_num + 1
                continue
            orders += 1

            if any("\n" in v or "\r" in v for v in row):
                problem("a value runs over several lines (stray quote mark?)")

            order_id = row[0].strip()
            if not order_id:
                problem("empty id")
            elif order_id in first_seen:
                problem(f"id {order_id!r} already used on line {first_seen[order_id]}")
            else:
                first_seen[order_id] = line

            if len(row) != len(COLUMNS):
                problem(f"{len(row)} columns instead of 4 (comma inside a value?)")
            else:
                customer, amount, day = (v.strip() for v in row[1:])

                if not customer:
                    problem("empty customer")

                # A strict pattern, because float() also accepts nan, inf, 1e3 and 1_000.
                number = re.fullmatch(r"-?(\d+(\.\d*)?|\.\d+)", amount, re.ASCII)
                if not number:
                    problem(f"amount {amount!r} is not a number")
                elif float(amount) < 0:
                    problem(f"amount {amount} is below zero")
                elif len(amount.partition(".")[2]) > 2:
                    problem(f"amount {amount} has more than 2 decimals")

                try:
                    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day, re.ASCII):
                        raise ValueError
                    if date.fromisoformat(day) > date.today():
                        problem(f"date {day} is in the future")
                except ValueError:
                    problem(f"date {day!r} is not a real YYYY-MM-DD date")

            line = reader.line_num + 1
    except csv.Error as e:
        problems.append(f"line {line}: broken CSV ({e}); the rest was not checked")
        return problems

    if not orders:
        problems.append("no orders in the file, only the header")
    return problems


def main():
    if len(sys.argv) != 2:
        problems = ["usage: python3 check.py orders.csv"]
    else:
        problems = check(sys.argv[1])
    for p in problems:
        print(p)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
