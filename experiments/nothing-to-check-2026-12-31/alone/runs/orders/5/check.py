#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date). Usage: python3 check.py orders.csv"""
import csv
import io
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]
EARLIEST = date(2000, 1, 1)  # anything older is taken to be a typo
AMOUNT = re.compile(r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def check_amount(text):
    # Not float() alone: it also accepts "nan", "inf", "1e3" and "1_000".
    if not AMOUNT.fullmatch(text):
        return f"amount is not a number: {ascii(text)}"
    if float(text) < 0:
        return f"amount is below zero: {text}"
    if len(text.partition(".")[2]) > 2:
        return f"amount has more than 2 decimals: {text}"
    return None


def check_date(text):
    if not DATE.fullmatch(text):
        return f"date is not written as YYYY-MM-DD: {ascii(text)}"
    try:
        day = date.fromisoformat(text)
    except ValueError:
        return f"date does not exist: {text}"
    if day > date.today():
        return f"date is in the future: {text}"
    if day < EARLIEST:
        return f"date is before {EARLIEST.year}: {text}"
    return None


def find_problems(path):
    """Return a list of (line number or None, message)."""
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError as e:
        return [(None, f"cannot read {path}: {e.strerror}")]

    # utf-8-sig drops the invisible mark Excel puts at the start of a file.
    # Bytes that are not UTF-8 become U+FFFD, so the other checks still run.
    text = raw.decode("utf-8-sig", errors="replace")
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)

    problems = []
    seen = {}  # id -> line where it first appeared
    orders = 0
    header_read = False
    line = 1
    try:
        for row in reader:
            start, line = line, reader.line_num + 1
            if not row:  # blank line
                continue

            if any("�" in field for field in row):
                problems.append((start, "unreadable characters (file is not saved as UTF-8?)"))

            if not header_read:
                header_read = True
                if [field.strip().lower() for field in row] != COLUMNS:
                    problems.append((start, "first line should be "
                                     f"{','.join(COLUMNS)}; no orders were checked"))
                    return problems
                continue

            orders += 1
            if reader.line_num > start:
                problems.append((start, f"one order runs over lines {start}-{reader.line_num} "
                                        "(stray quote mark?)"))
            if len(row) != len(COLUMNS):
                # The fields cannot be trusted to be in the right places.
                problems.append((start, f"expected 4 columns, found {len(row)} "
                                        "(comma inside a name or amount?)"))
                # Still remember the id, so a later copy of it is caught.
                order_id = row[0].strip()
                if order_id:
                    seen.setdefault(order_id, start)
                continue

            order_id, customer, amount, day = (field.strip() for field in row)
            if not order_id:
                problems.append((start, "id is empty"))
            elif order_id in seen:
                problems.append((start, f"id {ascii(order_id)} appears twice "
                                        f"(first on line {seen[order_id]})"))
            else:
                seen[order_id] = start
            if not customer:
                problems.append((start, "customer is empty"))
            for message in (check_amount(amount), check_date(day)):
                if message:
                    problems.append((start, message))
    except csv.Error as e:
        problems.append((line, f"broken CSV ({e}); nothing from this line on was checked"))
        return problems

    if not orders:
        problems.append((None, "the file contains no orders"))
    return problems


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py orders.csv", file=sys.stderr)
        return 2
    problems = find_problems(sys.argv[1])
    for line, message in problems:
        print(f"line {line}: {message}" if line else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
