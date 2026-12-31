#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date).

Usage: python3 check.py orders.csv
Exit code: 0 = all good, 1 = problems found, 2 = file could not be checked.
"""
import csv
import math
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check_amount(text):
    """Return a problem message, or None if the amount is fine."""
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
    """Return a problem message, or None if the date is a real YYYY-MM-DD date."""
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        try:
            date.fromisoformat(text)
            return None
        except ValueError:
            pass
    return f"not a real date (YYYY-MM-DD): {text!r}"


def check_file(path):
    """Return (number of orders, list of (line number, message))."""
    problems = []
    first_seen = {}  # id -> line where it first appeared
    orders = 0

    # utf-8-sig drops the invisible mark Excel puts at the start of a file
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f, strict=True)
        next_line = 1
        for row in reader:
            line, next_line = next_line, reader.line_num + 1
            row = [field.strip() for field in row]

            if not any(row) and len(row) <= 1:  # blank line
                continue
            if line == 1 and [field.lower() for field in row] == COLUMNS:
                continue

            orders += 1
            if len(row) != len(COLUMNS):
                problems.append((line, f"expected 4 columns, found {len(row)}"))
                continue

            order_id, customer, amount, order_date = row
            if not order_id:
                problems.append((line, "empty id"))
            elif order_id in first_seen:
                problems.append(
                    (line, f"id {order_id} already used on line {first_seen[order_id]}")
                )
            else:
                first_seen[order_id] = line

            if not customer:
                problems.append((line, "empty customer"))
            for message in (check_amount(amount), check_date(order_date)):
                if message:
                    problems.append((line, message))

    return orders, problems


def main():
    if len(sys.argv) != 2:
        print("COULD NOT CHECK: usage is python3 check.py orders.csv")
        return 2

    try:
        orders, problems = check_file(sys.argv[1])
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"COULD NOT CHECK: {error}")
        return 2

    if orders == 0:
        print("COULD NOT CHECK: there are no orders in the file")
        return 2

    for line, message in problems:
        print(f"Line {line}: {message}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
