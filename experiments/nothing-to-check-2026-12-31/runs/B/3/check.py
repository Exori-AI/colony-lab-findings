#!/usr/bin/env python3
"""Check the day's order export.  Usage: python3 check.py orders.csv

The last line is always "ALL GOOD" or "PROBLEMS: <number>".
Exit code is 0 when all is good, 1 otherwise.
"""
import csv
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def is_number(text):
    # Plain numbers only: float() alone would also accept "nan", "inf" and "1_000".
    return re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", text) is not None


def is_date(text):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return False
    try:
        date.fromisoformat(text)  # rejects dates such as 2026-02-30
    except ValueError:
        return False
    return True


def find_problems(path):
    problems = []
    first_seen = {}  # id -> line where it first appeared
    orders = 0
    line = 1  # line where the current row starts
    try:
        # utf-8-sig also copes with the invisible mark Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                return ["the file is empty"]
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"line 1: the columns should be {','.join(COLUMNS)}"]

            line = reader.line_num + 1
            for row in reader:
                start, line = line, reader.line_num + 1
                if not any(value.strip() for value in row):
                    continue  # blank line
                orders += 1
                if len(row) != len(COLUMNS):
                    problems.append(
                        f"line {start}: expected {len(COLUMNS)} values, found {len(row)}"
                    )
                    continue
                order_id, customer, amount, day = (value.strip() for value in row)

                if not order_id:
                    problems.append(f"line {start}: empty id")
                elif order_id in first_seen:
                    problems.append(
                        f"line {start}: id {order_id} already used on line {first_seen[order_id]}"
                    )
                else:
                    first_seen[order_id] = start

                if not customer:
                    problems.append(f"line {start}: empty customer")

                if not is_number(amount):
                    problems.append(f"line {start}: amount {amount!r} is not a number")
                elif float(amount) < 0:
                    problems.append(f"line {start}: amount {amount} is below zero")

                if not is_date(day):
                    problems.append(f"line {start}: date {day!r} is not a real date")
    except OSError as error:
        return [f"cannot read {path}: {error.strerror}"]
    except UnicodeDecodeError:
        return problems + ["the file is not UTF-8 text, so it was not fully checked"]
    except csv.Error as error:
        return problems + [f"line {line}: broken CSV ({error}), nothing after this was checked"]

    if orders == 0:
        problems.append("the file has no orders")
    return problems


def main():
    if len(sys.argv) != 2:
        problems = ["usage: python3 check.py orders.csv"]
    else:
        problems = find_problems(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
