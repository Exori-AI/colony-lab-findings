#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date).  Usage: python3 check.py orders.csv"""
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
    # float() also accepts "nan", "inf" and "1_000", which are not amounts here
    if not math.isfinite(value) or "_" in text:
        return f"amount is not a number: {text!r}"
    if value < 0:
        return f"amount is below zero: {text}"
    return None


def check_date(text):
    # The pattern fixes the layout; date() rejects days such as 2026-02-30
    match = re.fullmatch(r"([0-9]{4})-([0-9]{2})-([0-9]{2})", text)
    if match:
        try:
            date(*map(int, match.groups()))
            return None
        except ValueError:
            pass
    return f"not a real date (YYYY-MM-DD): {text!r}"


def find_problems(file):
    """Yield (line number, message) for each problem."""
    reader = csv.reader(file)
    header = next(reader, [])
    if [name.strip().lower() for name in header] != COLUMNS:
        yield 1, f"header should be {','.join(COLUMNS)}; rows not checked"
        return

    first_seen = {}  # id -> line where it first appeared
    end_of_previous = reader.line_num
    for row in reader:
        # A quoted field can span lines, so report the line the row starts on
        line = end_of_previous + 1
        end_of_previous = reader.line_num

        row = [field.strip() for field in row]
        if not any(row):
            continue  # blank line
        if len(row) != len(COLUMNS):
            yield line, f"expected {len(COLUMNS)} columns, found {len(row)}"
            continue

        order_id, customer, amount, order_date = row
        if not order_id:
            yield line, "empty id"
        elif order_id in first_seen:
            yield line, f"id {order_id} already used on line {first_seen[order_id]}"
        else:
            first_seen[order_id] = line

        if not customer:
            yield line, "empty customer"
        for message in (check_amount(amount), check_date(order_date)):
            if message:
                yield line, message


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py orders.csv")
        return 2

    count = 0
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file
        with open(sys.argv[1], newline="", encoding="utf-8-sig") as file:
            for line, message in find_problems(file):
                print(f"Line {line}: {message}")
                count += 1
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Could not read the whole file: {error}")
        count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
