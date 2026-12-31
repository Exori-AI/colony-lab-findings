#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date). Usage: python3 check.py orders.csv"""
import csv
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check(path):
    """Return a list of (line number or None, message)."""
    problems = []
    seen = {}  # id -> line where it first appeared
    rows = 0
    line = 1
    try:
        # utf-8-sig drops the marker Excel puts at the start of a file.
        with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                return [(None, "the file is empty")]
            if [h.strip().lower() for h in header] != COLUMNS:
                return [(1, f"first line should be {','.join(COLUMNS)} (comma separated), "
                            f"found {','.join(header)!r}; rows not checked")]

            while True:
                line = reader.line_num + 1  # where the next record starts
                row = next(reader, None)
                if row is None:
                    break
                if not row:  # blank line
                    continue
                rows += 1
                for message in check_row(row, line, seen):
                    problems.append((line, message))
    except OSError as e:
        return [(None, f"cannot read the file: {e.strerror}")]
    except csv.Error as e:
        problems.append((line, f"broken CSV ({e}); nothing from here on was checked"))
        return problems

    if rows == 0:
        problems.append((None, "there are no orders in the file"))
    return problems


def check_row(row, line, seen):
    if any("\n" in v or "\r" in v for v in row):
        yield "a value runs over several lines (stray quote mark?); those lines were not checked"
    if any("�" in v for v in row):
        yield "unreadable characters (save the file as UTF-8)"

    order_id = row[0].strip()
    if not order_id:
        yield "empty id"
    elif order_id in seen:
        yield f"id {order_id} appears twice (first on line {seen[order_id]})"
    else:
        seen[order_id] = line

    if len(row) != len(COLUMNS):
        yield (f"expected {len(COLUMNS)} values, found {len(row)} "
               "(a comma inside a name or amount?)")
        return  # the columns have shifted, so the other values can't be trusted

    customer, amount, day = (v.strip() for v in row[1:])

    if not customer:
        yield "empty customer"

    # Stricter than float(), which also accepts nan, inf, 1e5 and 1_000.
    if not re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", amount):
        yield f"amount is not a number: {amount!r}"
    elif float(amount) < 0:
        yield f"amount is below zero: {amount}"
    elif len(amount.partition(".")[2]) > 2:
        yield f"amount has more than 2 decimals: {amount}"

    try:
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
            raise ValueError
        parsed = date.fromisoformat(day)
    except ValueError:
        yield f"not a real date (need YYYY-MM-DD): {day!r}"
    else:
        if parsed > date.today():
            yield f"date is in the future: {day}"


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 check.py orders.csv")
        return 2
    problems = check(sys.argv[1])
    for line, message in problems:
        print(f"line {line}: {message}" if line else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
