#!/usr/bin/env python3
"""Check a day's order export:  python3 check.py orders.csv

Exit code: 0 = ALL GOOD, 1 = problems found.
"""

import csv
import math
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check_row(row):
    """Return the problems in one order, apart from duplicate ids."""
    order_id, customer, amount, day = row
    problems = []

    if not order_id:
        problems.append("empty id")
    if not customer:
        problems.append("empty customer")

    try:
        number = float(amount)
    except ValueError:
        number = math.nan
    if not math.isfinite(number):  # float() also accepts "nan" and "inf"
        problems.append(f"amount is not a number: {amount!r}")
    elif number < 0:
        problems.append(f"amount is below zero: {amount}")

    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
            raise ValueError
        date.fromisoformat(day)
    except ValueError:
        problems.append(f"not a real date (YYYY-MM-DD): {day!r}")

    return problems


def check_file(path):
    """Return (list of problem messages, number of orders read)."""
    problems = []
    orders = 0
    first_seen = {}  # id -> line where it first appeared
    line = 1  # line where the record being read starts

    try:
        # utf-8-sig drops the invisible mark some programs put at the start
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file, strict=True)

            header = next(reader, None)
            if header is None:
                return ["the file is empty"], 0
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"line 1: header should be {','.join(COLUMNS)}"], 0

            line = reader.line_num + 1
            for row in reader:
                if row:  # skip blank lines
                    orders += 1
                    row = [value.strip() for value in row]
                    if len(row) != len(COLUMNS):
                        problems.append(
                            f"line {line}: expected 4 columns, found {len(row)}"
                        )
                    else:
                        found = check_row(row)
                        order_id = row[0]
                        if order_id in first_seen:
                            found.append(
                                f"id {order_id} already used on line "
                                f"{first_seen[order_id]}"
                            )
                        elif order_id:
                            first_seen[order_id] = line
                        problems += [f"line {line}: {p}" for p in found]
                line = reader.line_num + 1
    except OSError as error:
        problems.append(f"cannot read {path}: {error.strerror}")
    except UnicodeDecodeError:
        problems.append("the file is not UTF-8 text, stopped checking")
    except csv.Error as error:
        problems.append(f"line {line}: broken CSV ({error}), stopped checking")

    return problems, orders


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py orders.csv")
        problems, orders = ["no file given"], 0
    else:
        problems, orders = check_file(sys.argv[1])

    for problem in problems:
        print(problem)
    print(f"Orders read: {orders}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
