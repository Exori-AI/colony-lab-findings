#!/usr/bin/env python3
"""Check an orders CSV with the columns id,customer,amount,date.

Usage: python3 check.py orders.csv
Exit code: 0 = all good, 1 = problems found, 2 = wrong usage.
"""
import csv
import io
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check_amount(text):
    # A plain pattern, because float() also accepts "nan", "inf" and "1_000".
    if not re.fullmatch(r"-?(\d+(\.\d*)?|\.\d+)", text, re.ASCII):
        return f"amount is not a number: {text!r}"
    if float(text) < 0:
        return f"amount is below zero: {text}"
    if len(text.partition(".")[2]) > 2:
        return f"amount has more than 2 decimals: {text}"
    return None


def check_date(text, today):
    match = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", text, re.ASCII)
    if not match:
        return f"date is not written as YYYY-MM-DD: {text!r}"
    try:
        day = date(*map(int, match.groups()))
    except ValueError:
        return f"date does not exist: {text}"
    if day > today:
        return f"date is in the future: {text}"
    return None


def find_problems(path, today):
    """Return a list of (line number or None, message)."""
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError as e:
        return [(None, f"cannot read {path}: {e.strerror}")]

    try:
        text = raw.decode("utf-8-sig")  # -sig drops the mark Excel puts first
    except UnicodeDecodeError as e:
        line = len(raw[: e.start + 1].splitlines())
        return [(line, "not UTF-8 text, save the file as 'CSV UTF-8' "
                       "(nothing was checked)")]

    reader = csv.reader(io.StringIO(text, newline=""),
                        skipinitialspace=True, strict=True)
    problems = []
    first_seen = {}  # id -> line where it first appeared
    header_read = False
    orders = 0
    line = 1
    try:
        for row in reader:
            start, line = line, reader.line_num + 1
            values = [v.strip() for v in row]

            if not header_read:
                if [v.lower() for v in values] != COLUMNS:
                    return [(start, "first line should be "
                                    f"{','.join(COLUMNS)} (rows not checked)")]
                header_read = True
                continue

            if not row:  # a completely blank line is harmless
                continue
            if not any(values):
                problems.append((start, "row has only empty values"))
                continue
            orders += 1

            if any("\n" in v or "\r" in v for v in row):
                problems.append((start, "a value runs over several lines, "
                                        "look for a stray quote"))
            if len(values) != len(COLUMNS):
                problems.append((start, f"expected {len(COLUMNS)} values, found "
                                        f"{len(values)} (a comma inside a name "
                                        "or amount?)"))
                continue  # the columns can't be trusted

            order_id, customer, amount, order_date = values
            if not order_id:
                problems.append((start, "id is empty"))
            elif order_id in first_seen:
                problems.append((start, f"id {order_id!r} already used on line "
                                        f"{first_seen[order_id]}"))
            else:
                first_seen[order_id] = start
            if not customer:
                problems.append((start, "customer is empty"))
            for message in (check_amount(amount), check_date(order_date, today)):
                if message:
                    problems.append((start, message))
    except csv.Error as e:
        problems.append((line, f"broken CSV from this line on ({e}), "
                               "the rest was not checked"))
        return problems

    if not header_read:
        problems.append((None, "the file is empty"))
    elif not orders:
        problems.append((None, "the file has a header but no orders"))
    return problems


def main(argv):
    if len(argv) != 2:
        print("Usage: python3 check.py orders.csv")
        return 2
    problems = find_problems(argv[1], date.today())
    for line, message in problems:
        print(f"line {line}: {message}" if line else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
