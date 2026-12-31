#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date): python3 check.py orders.csv"""

import csv
import io
import re
import sys
from datetime import date
from decimal import Decimal

COLUMNS = ["id", "customer", "amount", "date"]
NUMBER = re.compile(r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)")
ISO_DATE = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")


def check_amount(text):
    if not NUMBER.fullmatch(text):
        return f"amount is not a plain number: {text!r}"
    if Decimal(text) < 0:
        return f"amount is below zero: {text}"
    if len(text.partition(".")[2]) > 2:
        return f"amount has more than 2 decimal places: {text}"
    return None


def check_date(text):
    match = ISO_DATE.fullmatch(text)
    if not match:
        return f"date is not written as YYYY-MM-DD: {text!r}"
    try:
        day = date(*map(int, match.groups()))
    except ValueError:
        return f"date does not exist: {text}"
    if day > date.today():
        return f"date is in the future: {text}"
    return None


def find_problems(path):
    """Yield one message for each problem in the file."""
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as e:
        yield f"cannot read {path}: {e.strerror}"
        return
    try:
        text = data.decode("utf-8-sig")  # -sig drops the mark Excel adds
    except UnicodeDecodeError as e:
        line = data.count(b"\n", 0, e.start) + 1
        yield f"line {line}: not UTF-8 text (save as 'CSV UTF-8'); nothing checked"
        return

    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    seen = {}  # id -> line where it first appeared
    header_read = False
    orders = 0
    line = 1
    try:
        for row in reader:
            start, line = line, reader.line_num + 1
            where = f"line {start}"

            if not header_read:
                header_read = True
                if [c.strip().lower() for c in row] != COLUMNS:
                    yield (f"{where}: first line must be {','.join(COLUMNS)}; "
                           "rest of file not checked")
                    return
                continue

            if not row or (len(row) == 1 and not row[0].strip()):
                continue  # blank line
            orders += 1

            if any("\n" in c or "\r" in c for c in row):
                yield (f"{where}: a field runs on to line {reader.line_num} "
                       "(stray quote?)")
            if len(row) != len(COLUMNS):
                yield (f"{where}: has {len(row)} columns, expected "
                       f"{len(COLUMNS)} (comma inside a name or amount?)")
                continue

            order_id, customer, amount, when = (c.strip() for c in row)
            if not order_id:
                yield f"{where}: id is empty"
            elif order_id in seen:
                yield (f"{where}: id {order_id} already used on "
                       f"line {seen[order_id]}")
            else:
                seen[order_id] = start
            if not customer:
                yield f"{where}: customer is empty"
            for problem in (check_amount(amount), check_date(when)):
                if problem:
                    yield f"{where}: {problem}"
    except csv.Error as e:
        yield f"line {line}: broken quoting ({e}); rest of file not checked"
        return

    if not orders:
        yield "the file has no orders in it"


def main(argv):
    if len(argv) != 2:
        problems = ["usage: python3 check.py orders.csv"]
    else:
        problems = find_problems(argv[1])
    count = 0
    for problem in problems:
        print(problem)
        count += 1
    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
