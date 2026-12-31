#!/usr/bin/env python3
"""Check a daily orders export. Usage: python3 check.py orders.csv

The last line printed is always "ALL GOOD" or "PROBLEMS: <n>".
Exit status is 0 when all is good and 1 otherwise.
"""
import csv
import datetime
import re
import sys

COLUMNS = ["id", "customer", "amount", "date"]


def is_real_date(text):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def check(path):
    """Return (list of problems, number of order rows read)."""
    problems = []
    orders = 0
    first_seen = {}  # id -> line number
    line = 1         # line on which the current row starts

    try:
        # utf-8-sig also accepts the invisible mark Excel puts at the start.
        with open(path, newline="", encoding="utf-8-sig") as f:
            # strict: a stray quote is an error, not silently swallowed rows.
            reader = csv.reader(f, strict=True)

            header = next(reader, None)
            if header is None:
                return ["the file is empty"], 0
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"line 1: header should be {','.join(COLUMNS)}"], 0

            line = reader.line_num + 1
            for row in reader:
                here, line = line, reader.line_num + 1
                if not any(value.strip() for value in row) and len(row) <= 1:
                    continue  # blank line
                orders += 1

                if len(row) != len(COLUMNS):
                    problems.append(
                        f"line {here}: expected {len(COLUMNS)} columns, "
                        f"found {len(row)}")
                    continue

                order_id, customer, amount, date = (v.strip() for v in row)

                if not order_id:
                    problems.append(f"line {here}: empty id")
                elif order_id in first_seen:
                    problems.append(
                        f"line {here}: id {order_id} appears twice "
                        f"(first on line {first_seen[order_id]})")
                else:
                    first_seen[order_id] = here

                if not customer:
                    problems.append(f"line {here}: empty customer")

                # Plain numbers only: float() would accept "nan" and "inf".
                if not re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", amount):
                    problems.append(
                        f"line {here}: amount is not a number: {amount!r}")
                elif float(amount) < 0:
                    problems.append(f"line {here}: amount is below zero: {amount}")

                if not is_real_date(date):
                    problems.append(f"line {here}: not a real date: {date!r}")

    except OSError as e:
        problems.append(f"cannot read {path}: {e.strerror}")
    except UnicodeDecodeError:
        problems.append("the file is not UTF-8 text, stopped checking")
    except csv.Error as e:
        problems.append(
            f"line {line}: broken CSV ({e}), rest of file not checked")

    return problems, orders


def main():
    if len(sys.argv) != 2:
        problems, orders = ["usage: python3 check.py orders.csv"], 0
    else:
        problems, orders = check(sys.argv[1])

    for problem in problems:
        print(problem)
    print(f"Orders checked: {orders}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
