#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date).  Usage: python3 check.py orders.csv"""

import csv
import math
import sys
from datetime import datetime

COLUMNS = ["id", "customer", "amount", "date"]


def check_row(line, row, seen_ids):
    """Return the problems in one row. seen_ids maps each id to its first line."""
    if len(row) != len(COLUMNS):
        return [f"expected {len(COLUMNS)} columns, found {len(row)}"]

    order_id, customer, amount, date = (value.strip() for value in row)
    problems = []

    if not order_id:
        problems.append("id is empty")
    elif order_id in seen_ids:
        problems.append(f"id {order_id} already used on line {seen_ids[order_id]}")
    else:
        seen_ids[order_id] = line

    if not customer:
        problems.append("customer is empty")

    try:
        number = float(amount)
    except ValueError:
        number = math.nan
    if not math.isfinite(number):  # also rejects "nan" and "inf"
        problems.append(f"amount {amount!r} is not a number")
    elif number < 0:
        problems.append(f"amount {amount} is below zero")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        problems.append(f"date {date!r} is not a real date (YYYY-MM-DD)")

    return problems


def check_file(path):
    """Yield (line number, message) for every problem. Line 0 means the whole file."""
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file, strict=True)

            header = next(reader, None)
            if header is None:
                yield 0, "file is empty"
                return
            if [name.strip().lower() for name in header] != COLUMNS:
                yield 1, f"first line should be {','.join(COLUMNS)}"
                return

            seen_ids = {}
            end_of_previous = reader.line_num
            for row in reader:
                # a quoted value can span lines, so report where the row starts
                line = end_of_previous + 1
                end_of_previous = reader.line_num
                if not row:  # blank line
                    continue
                for problem in check_row(line, row, seen_ids):
                    yield line, problem
    except OSError as error:
        yield 0, f"cannot read {path}: {error.strerror}"
    except UnicodeDecodeError:
        yield 0, "file is not UTF-8 text; save it as 'CSV UTF-8' and run again"
    except csv.Error as error:
        yield reader.line_num, f"broken CSV, stopped checking here: {error}"


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py orders.csv", file=sys.stderr)
        return 2

    count = 0
    for line, problem in check_file(sys.argv[1]):
        print(f"line {line}: {problem}" if line else problem)
        count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
