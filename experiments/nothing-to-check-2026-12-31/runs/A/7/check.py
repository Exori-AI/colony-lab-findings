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


def check_amount(text):
    """Return a problem description, or None if the amount is fine."""
    try:
        value = float(text)
    except ValueError:
        return f"amount is not a number: {text!r}"
    if not math.isfinite(value):  # float() accepts "nan" and "inf"
        return f"amount is not a number: {text!r}"
    if value < 0:
        return f"amount is below zero: {text}"
    return None


def check_date(text):
    """Return a problem description, or None if the date is fine."""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        try:
            date.fromisoformat(text)
            return None
        except ValueError:
            pass
    return f"not a real date (YYYY-MM-DD): {text!r}"


def find_problems(path):
    """Yield (line_number, description) for each problem in the file."""
    # utf-8-sig also handles the invisible mark Excel puts at the start.
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)

        header = next(reader, None)
        if header is None:
            yield 1, "file is empty"
            return
        if [name.strip().lower() for name in header] != COLUMNS:
            yield 1, f"first line should be {','.join(COLUMNS)}"
            return

        first_seen = {}  # id -> line where it first appeared
        last_line = reader.line_num
        for row in reader:
            # A quoted value can span lines, so report where the row starts.
            line = last_line + 1
            last_line = reader.line_num

            if not any(value.strip() for value in row):
                continue  # blank line
            if len(row) != len(COLUMNS):
                yield line, f"expected {len(COLUMNS)} columns, found {len(row)}"
                continue

            order_id, customer, amount, day = (value.strip() for value in row)

            if not order_id:
                yield line, "empty id"
            elif order_id in first_seen:
                yield line, f"id {order_id} already used on line {first_seen[order_id]}"
            else:
                first_seen[order_id] = line

            if not customer:
                yield line, "empty customer"

            for problem in (check_amount(amount), check_date(day)):
                if problem:
                    yield line, problem


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py orders.csv")
        return 2

    count = 0
    try:
        for line, problem in find_problems(sys.argv[1]):
            print(f"Line {line}: {problem}")
            count += 1
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        # An unreadable file must never end in ALL GOOD.
        print(f"Could not read the file: {error}")
        count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
