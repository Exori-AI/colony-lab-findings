#!/usr/bin/env python3
"""Check an orders CSV for problems. Usage: python3 check.py orders.csv"""

import csv
import datetime
import re
import sys

COLUMNS = ["id", "customer", "amount", "date"]


def amount_problem(text):
    # Plain numbers only, so "nan", "inf", "1e3" and "24,90" are rejected.
    if not re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", text):
        return f"amount is not a number: {text!r}"
    if float(text) < 0:
        return f"amount is below zero: {text}"
    return None


def date_problem(text):
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        try:
            datetime.date.fromisoformat(text)
            return None
        except ValueError:
            pass
    return f"not a real date (YYYY-MM-DD): {text!r}"


def check(path):
    """Return (list of problems, number of orders checked)."""
    problems = []
    orders = 0
    first_seen = {}  # id -> line where it first appeared
    line = 1  # line where the current row starts

    try:
        # utf-8-sig also accepts the invisible mark Excel puts at the start.
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)

            header = next(reader, None)
            if header is None:
                return ["The file is empty"], 0
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"Line 1: header should be {','.join(COLUMNS)}"], 0

            line = reader.line_num + 1
            for row in reader:
                if any(field.strip() for field in row):  # skip blank lines
                    orders += 1
                    if len(row) != len(COLUMNS):
                        problems.append(
                            f"Line {line}: expected {len(COLUMNS)} fields, got {len(row)}"
                        )
                    else:
                        order_id, customer, amount, date = (x.strip() for x in row)

                        if not order_id:
                            problems.append(f"Line {line}: id is empty")
                        elif order_id in first_seen:
                            problems.append(
                                f"Line {line}: id {order_id} already used on line {first_seen[order_id]}"
                            )
                        else:
                            first_seen[order_id] = line

                        if not customer:
                            problems.append(f"Line {line}: customer is empty")

                        for problem in (amount_problem(amount), date_problem(date)):
                            if problem:
                                problems.append(f"Line {line}: {problem}")
                line = reader.line_num + 1
    except OSError as e:
        problems.append(f"Cannot read {path}: {e.strerror}")
    except UnicodeDecodeError:
        problems.append("The file is not UTF-8 text, so it could not be fully checked")
    except csv.Error as e:
        problems.append(f"Line {line}: broken CSV ({e}), nothing after this was checked")
    else:
        if orders == 0:
            problems.append("The file has a header but no orders")

    return problems, orders


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py orders.csv")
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
