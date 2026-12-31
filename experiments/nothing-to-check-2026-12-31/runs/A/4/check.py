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


def is_number(text):
    try:
        value = float(text)
    except ValueError:
        return False
    # float() also accepts "nan", "inf" and "1_000"
    return math.isfinite(value) and "_" not in text


def is_real_date(text):
    # Only YYYY-MM-DD; fromisoformat() alone would accept other layouts too
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return False
    try:
        date.fromisoformat(text)
    except ValueError:
        return False
    return True


def find_problems(file):
    """Yield one message for each problem in the open CSV file."""
    # strict=True makes a stray quote an error instead of silently
    # swallowing the lines after it
    reader = csv.reader(file, strict=True)
    first_seen = {}  # id -> line number
    line = 1  # line where the current row starts

    try:
        header = next(reader, None)
        if header is None:
            yield "the file is empty"
            return
        if [name.strip().lower() for name in header] != COLUMNS:
            yield f"line 1: header should be {','.join(COLUMNS)} (rows not checked)"
            return

        line = reader.line_num + 1
        for row in reader:
            if not row:  # blank line
                pass
            elif len(row) != len(COLUMNS):
                yield f"line {line}: expected {len(COLUMNS)} columns, found {len(row)}"
            else:
                order_id, customer, amount, day = (value.strip() for value in row)

                if not order_id:
                    yield f"line {line}: empty id"
                elif order_id in first_seen:
                    yield (f"line {line}: id {order_id} appears twice "
                           f"(first on line {first_seen[order_id]})")
                else:
                    first_seen[order_id] = line

                if not customer:
                    yield f"line {line}: empty customer"

                if not is_number(amount):
                    yield f"line {line}: amount is not a number: {amount!r}"
                elif float(amount) < 0:
                    yield f"line {line}: amount is below zero: {amount}"

                if not is_real_date(day):
                    yield f"line {line}: not a real date: {day!r}"

            line = reader.line_num + 1
    except csv.Error as error:
        yield f"line {line}: broken CSV, nothing after this was checked ({error})"
    except UnicodeDecodeError:
        yield "the file is not UTF-8 text, so it was not fully checked"


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py orders.csv", file=sys.stderr)
        return 2

    count = 0
    try:
        # utf-8-sig drops the invisible marker Excel puts at the start
        with open(sys.argv[1], newline="", encoding="utf-8-sig") as file:
            for problem in find_problems(file):
                print(problem)
                count += 1
    except OSError as error:
        print(f"cannot read the file: {error}")
        count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
