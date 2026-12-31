#!/usr/bin/env python3
"""Check a day's order export.  Usage: python3 check.py orders.csv

The last line printed is "ALL GOOD" or "PROBLEMS: <n>".
Exit status is 0 if all is good, 1 if not.
"""
import csv
import math
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check_amount(text):
    try:
        value = float(text)
    except ValueError:
        value = math.nan
    # float() also accepts "nan", "inf" and "1_000", which are not amounts.
    if not math.isfinite(value) or "_" in text:
        return f"amount is not a number: {text!r}"
    if value < 0:
        return f"amount is below zero: {text}"
    return None


def check_date(text):
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        try:
            date.fromisoformat(text)
            return None
        except ValueError:
            pass
    return f"not a real date (YYYY-MM-DD): {text!r}"


def check_file(path):
    """Return (list of problems, number of orders read)."""
    problems = []
    orders = 0
    first_seen = {}  # id -> line number
    line = 1  # line on which the row being read starts

    try:
        # utf-8-sig drops the invisible mark some programs put at the start.
        with open(path, encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f, strict=True)

            header = next(reader, None)
            if header is None:
                return ["the file is empty"], 0
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"line 1: the first line should be {','.join(COLUMNS)}"], 0

            line = reader.line_num + 1
            for row in reader:
                start, line = line, reader.line_num + 1
                if not any(field.strip() for field in row) and len(row) <= 1:
                    continue  # blank line
                orders += 1

                if len(row) != len(COLUMNS):
                    problems.append(
                        f"line {start}: expected {len(COLUMNS)} columns, found {len(row)}"
                    )
                    continue
                order_id, customer, amount, day = (field.strip() for field in row)

                if not order_id:
                    problems.append(f"line {start}: empty id")
                elif order_id in first_seen:
                    problems.append(
                        f"line {start}: id {order_id} appears twice "
                        f"(first on line {first_seen[order_id]})"
                    )
                else:
                    first_seen[order_id] = start

                if not customer:
                    problems.append(f"line {start}: empty customer")

                for problem in (check_amount(amount), check_date(day)):
                    if problem:
                        problems.append(f"line {start}: {problem}")
    except OSError as error:
        problems.append(f"cannot read {path}: {error.strerror}")
    except UnicodeDecodeError:
        problems.append(f"cannot read {path}: it is not UTF-8 text")
    except csv.Error as error:
        problems.append(
            f"line {line}: broken CSV ({error}), the rest of the file was not checked"
        )

    return problems, orders


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py orders.csv")
        print("PROBLEMS: 1")
        return 1

    problems, orders = check_file(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"Orders read: {orders}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
