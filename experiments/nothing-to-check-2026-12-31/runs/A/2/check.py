#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date) for problems.

Usage: python3 check.py orders.csv
"""
import csv
import math
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check(path):
    """Print each problem found in the file and return how many there were."""
    count = 0
    line = 1  # line on which the current row starts

    def problem(message):
        nonlocal count
        count += 1
        print(f"Line {line}: {message}")

    seen = {}  # id -> line where it first appeared
    try:
        # utf-8-sig also accepts the invisible marker Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)

            header = next(reader, [])
            if [name.strip().lower() for name in header] != COLUMNS:
                problem(f"the first line should be {','.join(COLUMNS)}")
                return count

            line = reader.line_num + 1
            for row in reader:
                if not row:  # blank line
                    pass
                elif len(row) != len(COLUMNS):
                    problem(f"expected {len(COLUMNS)} columns, found {len(row)}")
                else:
                    order_id, customer, amount, day = (v.strip() for v in row)

                    if not order_id:
                        problem("empty id")
                    elif order_id in seen:
                        problem(f"id {order_id} already used on line {seen[order_id]}")
                    else:
                        seen[order_id] = line

                    if not customer:
                        problem("empty customer")

                    try:
                        number = float(amount)
                    except ValueError:
                        number = math.nan
                    if not math.isfinite(number):  # also rejects "nan" and "inf"
                        problem(f"amount {amount!r} is not a number")
                    elif number < 0:
                        problem(f"amount {amount} is below zero")

                    try:
                        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
                            raise ValueError
                        date.fromisoformat(day)
                    except ValueError:
                        problem(f"date {day!r} is not a real YYYY-MM-DD date")

                line = reader.line_num + 1
    except OSError as error:
        count += 1
        print(f"Cannot open {path}: {error.strerror}")
    except UnicodeDecodeError:
        count += 1
        print(f"Cannot read {path}: it is not UTF-8 text (stopped checking)")
    except csv.Error as error:
        problem(f"broken CSV, stopped checking ({error})")

    return count


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py orders.csv")
        return 2
    count = check(sys.argv[1])
    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
