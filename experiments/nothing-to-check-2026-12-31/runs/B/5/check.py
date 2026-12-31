#!/usr/bin/env python3
"""Check a day's order export. Usage: python3 check.py orders.csv

The last line printed is "ALL GOOD" or "PROBLEMS: N".
Exit code: 0 if all good, 1 if there are problems.
"""
import csv
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]
NUMBER = re.compile(r"[+-]?(\d+(\.\d*)?|\.\d+)", re.ASCII)
DATE = re.compile(r"\d{4}-\d{2}-\d{2}", re.ASCII)


def is_real_date(text):
    if not DATE.fullmatch(text):
        return False
    try:
        date.fromisoformat(text)
    except ValueError:
        return False
    return True


def check(path):
    """Return (list of problems, number of order rows read)."""
    problems = []
    orders = 0
    first_seen = {}  # id -> line where it first appeared
    line = 1         # line where the current row starts
    try:
        # utf-8-sig also accepts the invisible BOM that Excel adds
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)

            header = next(reader, None)
            if header is None:
                return ["The file is empty"], 0
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"Line 1: the header should be {','.join(COLUMNS)}"], 0

            line = reader.line_num + 1
            for row in reader:
                start, line = line, reader.line_num + 1
                if not row:  # blank line
                    continue
                orders += 1

                if len(row) != len(COLUMNS):
                    problems.append(
                        f"Line {start}: expected {len(COLUMNS)} columns, found {len(row)}")
                    continue

                order_id, customer, amount, day = (value.strip() for value in row)

                if not order_id:
                    problems.append(f"Line {start}: empty id")
                elif order_id in first_seen:
                    problems.append(
                        f"Line {start}: id {order_id} already used on line {first_seen[order_id]}")
                else:
                    first_seen[order_id] = start

                if not customer:
                    problems.append(f"Line {start}: empty customer")

                if not NUMBER.fullmatch(amount):
                    problems.append(f"Line {start}: amount {amount!r} is not a number")
                elif float(amount) < 0:
                    problems.append(f"Line {start}: amount {amount} is below zero")

                if not is_real_date(day):
                    problems.append(f"Line {start}: date {day!r} is not a real date")
    except OSError as error:
        problems.append(f"Cannot read {path}: {error.strerror}")
    except UnicodeDecodeError:
        problems.append("The file is not UTF-8 text; checking stopped")
    except csv.Error as error:
        problems.append(f"Line {line}: broken CSV ({error}); checking stopped")
    return problems, orders


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py orders.csv")
        print("PROBLEMS: 1")
        return 1

    problems, orders = check(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"Order rows read: {orders}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
