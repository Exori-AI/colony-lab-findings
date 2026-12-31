#!/usr/bin/env python3
"""Check a day's order export. Usage: python3 check.py orders.csv

The last line printed is ALL GOOD or PROBLEMS: n.
The exit code is 0 for ALL GOOD and 1 otherwise.
"""

import csv
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def is_number(text):
    # Stricter than float(), which also accepts "nan", "inf" and "1_000".
    return re.fullmatch(r"-?(\d+(\.\d*)?|\.\d+)", text, re.ASCII) is not None


def is_real_date(text):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text, re.ASCII):
        return False
    try:
        date.fromisoformat(text)
    except ValueError:  # for example 2026-02-30
        return False
    return True


def check(path):
    """Return (list of problems, number of orders read)."""
    problems = []
    orders = 0
    first_seen = {}  # id -> line where it first appeared
    line = 1  # line on which the row being read starts

    try:
        # utf-8-sig also copes with the invisible mark Excel puts at the start.
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file, strict=True)

            header = next(reader, None)
            if header is None:
                return ["line 1: the file is empty"], 0
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"line 1: the columns should be {','.join(COLUMNS)}"], 0

            line = reader.line_num + 1
            for row in reader:
                start, line = line, reader.line_num + 1
                if not any(value.strip() for value in row) and len(row) <= 1:
                    continue  # blank line
                orders += 1

                def problem(message):
                    problems.append(f"line {start}: {message}")

                # A stray quote can silently swallow the following orders.
                if any("\n" in value or "\r" in value for value in row):
                    problem("line break inside a value (stray quote?)")
                if len(row) != len(COLUMNS):
                    problem(f"expected {len(COLUMNS)} values, found {len(row)}")
                    continue

                order_id, customer, amount, day = (v.strip() for v in row)

                if not order_id:
                    problem("empty id")
                elif order_id in first_seen:
                    problem(f"id {order_id} already used on line {first_seen[order_id]}")
                else:
                    first_seen[order_id] = start

                if not customer:
                    problem("empty customer")

                if not is_number(amount):
                    problem(f"amount is not a number: {amount!r}")
                elif float(amount) < 0:
                    problem(f"amount is below zero: {amount}")

                if not is_real_date(day):
                    problem(f"not a real date (YYYY-MM-DD): {day!r}")

    except OSError as error:
        problems.append(f"cannot read {path}: {error.strerror}")
    except UnicodeDecodeError:
        problems.append(f"{path} is not UTF-8 text, so it was not fully checked")
    except csv.Error as error:
        problems.append(f"line {line}: broken CSV ({error}), nothing after this was checked")

    return problems, orders


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py orders.csv")
        print("PROBLEMS: 1")
        return 1

    problems, orders = check(sys.argv[1])
    for text in problems:
        print(text)
    print(f"Orders read: {orders}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
