#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date) for problems.

Usage: python3 check.py orders.csv
"""
import csv
import datetime
import math
import re
import sys

COLUMNS = ["id", "customer", "amount", "date"]


def is_number(text):
    try:
        value = float(text)
    except ValueError:
        return False
    # float() also accepts "nan", "inf" and "1_000"
    return math.isfinite(value) and "_" not in text


def is_date(text):
    # Require YYYY-MM-DD, then let datetime reject things like 2026-02-30
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def find_problems(path):
    problems = []
    first_seen = {}  # id -> line where it first appeared
    line = 1  # line where the current row starts

    try:
        # utf-8-sig drops the invisible marker Excel puts at the start
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)

            header = next(reader, None)
            if header is None:
                return ["line 1: file is empty"]
            if [name.strip().lower() for name in header] != COLUMNS:
                return [f"line 1: header should be {','.join(COLUMNS)}"]

            line = reader.line_num + 1
            for row in reader:
                if any(field.strip() for field in row):  # skip blank lines
                    if len(row) != len(COLUMNS):
                        problems.append(
                            f"line {line}: expected {len(COLUMNS)} columns, "
                            f"found {len(row)}"
                        )
                    else:
                        order_id, customer, amount, date = (x.strip() for x in row)

                        if not order_id:
                            problems.append(f"line {line}: empty id")
                        elif order_id in first_seen:
                            problems.append(
                                f"line {line}: id {order_id} already used "
                                f"on line {first_seen[order_id]}"
                            )
                        else:
                            first_seen[order_id] = line

                        if not customer:
                            problems.append(f"line {line}: empty customer")

                        if not is_number(amount):
                            problems.append(
                                f"line {line}: amount {amount!r} is not a number"
                            )
                        elif float(amount) < 0:
                            problems.append(f"line {line}: amount {amount} is below zero")

                        if not is_date(date):
                            problems.append(
                                f"line {line}: date {date!r} is not a real "
                                f"YYYY-MM-DD date"
                            )
                line = reader.line_num + 1
    except OSError as e:
        problems.append(f"cannot read {path}: {e.strerror}")
    except UnicodeDecodeError:
        problems.append(f"{path} is not UTF-8 text, stopped checking")
    except csv.Error as e:
        problems.append(f"line {line}: broken CSV ({e}), stopped checking")

    return problems


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py orders.csv", file=sys.stderr)
        return 2

    problems = find_problems(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
