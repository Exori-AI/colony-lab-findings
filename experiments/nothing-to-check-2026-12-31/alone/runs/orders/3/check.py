#!/usr/bin/env python3
"""Check an orders CSV (id,customer,amount,date). Usage: python3 check.py orders.csv"""
import csv
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def find_problems(f):
    """Yield (line_number, message) for every problem in the open file."""
    reader = csv.reader(f, strict=True)
    seen = {}  # id -> line where it first appeared
    header_read = False
    orders = 0
    end = 0  # last line of the previous record

    try:
        for row in reader:
            line, end = end + 1, reader.line_num
            cells = [c.strip() for c in row]

            if not header_read:
                header_read = True
                if [c.lower() for c in cells] != COLUMNS:
                    yield line, f"first line must be {','.join(COLUMNS)} (rows not checked)"
                    return
                continue

            if not any(cells):
                if cells:  # ",,," is a problem, a truly blank line is not
                    yield line, "row has only empty fields"
                continue
            orders += 1

            if end > line:
                yield line, f"line break inside a field, record runs to line {end} (stray quote?)"
            if any("�" in c for c in cells):
                yield line, "unreadable characters (file is not saved as UTF-8)"

            order_id = cells[0]
            if not order_id:
                yield line, "empty id"
            elif order_id in seen:
                yield line, f"id {order_id!r} appears twice (first on line {seen[order_id]})"
            else:
                seen[order_id] = line

            if len(cells) != len(COLUMNS):
                yield line, (f"expected {len(COLUMNS)} fields, found {len(cells)} "
                             "(comma inside a name or amount?)")
                continue
            _, customer, amount, day = cells

            if not customer:
                yield line, "empty customer"

            # Stricter than float(), which accepts "nan", "inf" and "1_000".
            number = re.fullmatch(r"-?(?:[0-9]+(?:\.([0-9]*))?|\.([0-9]+))", amount)
            if not number:
                yield line, f"amount is not a plain number: {amount!r}"
            elif float(amount) < 0:
                yield line, f"amount is below zero: {amount}"
            elif len(number[1] or number[2] or "") > 2:
                yield line, f"amount has more than 2 decimals: {amount}"

            # The pattern pins the format; fromisoformat() rejects e.g. 30 February.
            try:
                if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
                    raise ValueError
                parsed = date.fromisoformat(day)
            except ValueError:
                yield line, f"not a real YYYY-MM-DD date: {day!r}"
            else:
                if parsed > date.today():
                    yield line, f"date is in the future: {day}"
    except csv.Error as error:
        yield end + 1, f"broken CSV, nothing from here on was checked: {error}"
        return

    if not orders:
        yield 1, "no orders in the file"


def main(args):
    count = 0
    if len(args) != 1:
        print("usage: python3 check.py orders.csv")
        count = 1
    else:
        try:
            # utf-8-sig drops the invisible mark Excel puts at the start of a file.
            with open(args[0], newline="", encoding="utf-8-sig", errors="replace") as f:
                for line, message in find_problems(f):
                    print(f"line {line}: {message}")
                    count += 1
        except OSError as error:
            print(f"cannot read {args[0]}: {error.strerror}")
            count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
