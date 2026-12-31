#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date). Usage: python3 check.py orders.csv"""

import csv
import datetime
import re
import sys

COLUMNS = ["id", "customer", "amount", "date"]


def is_real_date(text):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def check(path):
    """Return (list of problems, number of orders read)."""
    problems = []
    orders = 0
    seen = {}  # id -> line where it first appeared
    line = 1  # line on which the next record starts

    try:
        # utf-8-sig also accepts the invisible mark Excel puts at the start.
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            first = True
            for row in reader:
                start, line = line, reader.line_num + 1
                row = [value.strip() for value in row]
                if not any(row) and len(row) <= 1:
                    continue  # blank line

                if first:
                    first = False
                    # A header is optional, but if present it must be right.
                    if row[0].lower() == "id":
                        if [value.lower() for value in row] != COLUMNS:
                            problems.append(f"line {start}: header should be {','.join(COLUMNS)}")
                        continue

                orders += 1
                if len(row) != len(COLUMNS):
                    problems.append(f"line {start}: expected 4 columns, found {len(row)}")
                    continue

                order_id, customer, amount, date = row
                if not order_id:
                    problems.append(f"line {start}: empty id")
                elif order_id in seen:
                    problems.append(f"line {start}: id {order_id} already used on line {seen[order_id]}")
                else:
                    seen[order_id] = start

                if not customer:
                    problems.append(f"line {start}: empty customer")

                if not re.fullmatch(r"-?(\d+(\.\d*)?|\.\d+)", amount):
                    problems.append(f"line {start}: amount is not a number: {amount!r}")
                elif float(amount) < 0:
                    problems.append(f"line {start}: amount is below zero: {amount}")

                if not is_real_date(date):
                    problems.append(f"line {start}: not a real date: {date!r}")

            if first:
                problems.append("file is empty (did the export fail?)")
    except OSError as e:
        problems.append(f"cannot read {path}: {e.strerror}")
    except UnicodeDecodeError:
        problems.append(f"{path} is not UTF-8 text, check stopped")
    except csv.Error as e:
        problems.append(f"line {line}: broken CSV ({e}), check stopped")

    return problems, orders


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py orders.csv")
        print("PROBLEMS: 1")
        return 1

    problems, orders = check(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"Orders checked: {orders}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
