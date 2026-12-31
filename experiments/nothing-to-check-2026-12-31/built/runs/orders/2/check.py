#!/usr/bin/env python3
"""Check the nightly order export. Usage: python3 check.py orders.csv"""
import csv
import re
import sys
from datetime import date, timedelta
from decimal import Decimal

COLUMNS = ["id", "customer", "amount", "date"]


def check(path, today):
    problems = []
    seen = {}       # id -> line where it first appeared
    orders = 0
    newest = None   # latest order date that is not in the future

    # utf-8-sig drops the invisible mark Excel puts at the start of a file.
    with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
        reader = csv.reader(f, strict=True)
        header = next(reader, None)
        if header is None:
            return ["File is empty. Did the export fail?"]
        if [h.strip().lower() for h in header] != COLUMNS:
            return [f"Line 1: header should be {','.join(COLUMNS)} "
                    f"but is {','.join(header)!r}. Rows were not checked."]

        end = reader.line_num
        for row in reader:
            line, end = end + 1, reader.line_num  # a quoted field can span lines
            row = [value.strip() for value in row]
            if not any(row):
                continue
            orders += 1

            def bad(message):
                problems.append(f"Line {line}: {message}")

            if any("�" in value for value in row):
                bad("has characters that are not valid UTF-8")
            if len(row) != len(COLUMNS):
                bad(f"has {len(row)} columns instead of {len(COLUMNS)} "
                    "(stray comma or cut-off line?)")
                continue
            order_id, customer, amount, day = row

            if not order_id:
                bad("id is empty")
            elif order_id in seen:
                bad(f"id {order_id!r} already used on line {seen[order_id]}")
            else:
                seen[order_id] = line

            if not customer:
                bad("customer is empty")

            # Plain digits only: float() would also accept "nan" and "inf".
            if not re.fullmatch(r"-?(\d+(\.\d*)?|\.\d+)", amount, re.ASCII):
                bad(f"amount {amount!r} is not a number")
            elif Decimal(amount) < 0:
                bad(f"amount {amount} is below zero")

            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day, re.ASCII):
                    raise ValueError
                parsed = date.fromisoformat(day)
            except ValueError:
                bad(f"date {day!r} is not a real date (YYYY-MM-DD)")
                continue
            if parsed > today:
                bad(f"date {day} is in the future")
            elif newest is None or parsed > newest:
                newest = parsed

    if orders == 0:
        problems.append("File has no orders. Did the export fail?")
    # Yesterday is allowed, so that a run just after midnight still passes.
    elif newest is not None and newest < today - timedelta(days=1):
        problems.append(f"Newest order is from {newest}. Is this an old export?")
    return problems


def main():
    # Never crash on printing a name the terminal or cron log cannot show.
    sys.stdout.reconfigure(errors="backslashreplace")

    if len(sys.argv) != 2:
        problems = ["Usage: python3 check.py orders.csv"]
    else:
        try:
            problems = check(sys.argv[1], date.today())
        except (OSError, csv.Error) as error:
            problems = [f"Could not read the whole file: {error}"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
