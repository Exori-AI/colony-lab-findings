#!/usr/bin/env python3
"""Check an orders CSV export. Usage: python3 check.py orders.csv

The last line printed is always "ALL GOOD" or "PROBLEMS: <number>".
Exit code: 0 if all good, 1 if there are problems.
"""

import csv
import io
import math
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check_amount(text):
    try:
        value = float(text)
    except ValueError:
        return f"amount is not a number: {text!r}"
    if not math.isfinite(value):  # float() also accepts "nan" and "inf"
        return f"amount is not a number: {text!r}"
    if value < 0:
        return f"amount is below zero: {text}"
    return None


def check_date(text):
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        try:
            date.fromisoformat(text)
            return None
        except ValueError:  # right shape, but no such day, e.g. 2026-02-30
            pass
    return f"date is not a real YYYY-MM-DD date: {text!r}"


def check(path):
    """Return (list of problems, number of order rows read)."""
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as e:
        return [f"cannot open {path}: {e.strerror}"], 0

    try:
        text = data.decode("utf-8-sig")  # -sig drops the BOM Excel adds
    except UnicodeDecodeError as e:
        line = e.object[: e.start].count(b"\n") + 1
        return [f"line {line}: not valid UTF-8 text, rest of file not checked"], 0

    problems = []
    rows = 0
    first_seen = {}  # id -> line number where it first appeared
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    line = 1  # line on which the current record starts

    try:
        header = next(reader, None)
        if header is None:
            return ["the file is empty"], 0
        if [name.strip().lower() for name in header] != COLUMNS:
            return [f"line 1: header should be {','.join(COLUMNS)}, "
                    f"found {','.join(header)!r}"], 0

        line = reader.line_num + 1
        for row in reader:
            start, line = line, reader.line_num + 1
            if not row:  # blank line
                continue
            rows += 1

            if len(row) != len(COLUMNS):
                problems.append(f"line {start}: expected {len(COLUMNS)} "
                                f"columns, found {len(row)}")
                continue

            order_id, customer, amount, day = (value.strip() for value in row)

            if not order_id:
                problems.append(f"line {start}: empty id")
            elif order_id in first_seen:
                problems.append(f"line {start}: id {order_id} already used "
                                f"on line {first_seen[order_id]}")
            else:
                first_seen[order_id] = start

            if not customer:
                problems.append(f"line {start}: empty customer")

            for problem in (check_amount(amount), check_date(day)):
                if problem:
                    problems.append(f"line {start}: {problem}")
    except csv.Error as e:
        problems.append(f"line {line}: broken CSV ({e}), "
                        "rest of file not checked")

    return problems, rows


def main():
    if len(sys.argv) != 2:
        problems, rows = ["usage: python3 check.py orders.csv"], 0
    else:
        problems, rows = check(sys.argv[1])

    for problem in problems:
        print(problem)
    print(f"Order rows read: {rows}")
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
