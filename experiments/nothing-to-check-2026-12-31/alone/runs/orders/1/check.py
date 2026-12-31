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
    orders = 0
    today = date.today()
    line = 1  # line where the row being read starts
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file
        with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                return [(None, "the file is empty")]
            if [h.strip().lower() for h in header] != COLUMNS:
                return [(1, "first line must be id,customer,amount,date "
                            "(nothing else was checked)")]
            line = reader.line_num + 1
            for row in reader:
                start, line = line, reader.line_num + 1
                if not any(field.strip() for field in row) and len(row) <= 1:
                    continue  # blank line
                orders += 1

                def bad(message):
                    problems.append((start, message))

                if any("�" in field for field in row):
                    bad("unreadable characters (save the file as UTF-8)")
                if any("\n" in field or "\r" in field for field in row):
                    bad("a field runs over several lines (stray quote?)")
                if len(row) != len(COLUMNS):
                    bad(f"expected 4 columns, found {len(row)} "
                        "(a comma inside a name or amount?)")
                    continue

                order_id, customer, amount, day = (field.strip() for field in row)

                if not order_id:
                    bad("empty id")
                elif order_id in seen:
                    bad(f"id {order_id} already used on line {seen[order_id]}")
                else:
                    seen[order_id] = start

                if not customer:
                    bad("empty customer")

                # float() would also accept nan, inf, 1e3 and 1_000
                number = re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", amount)
                if not number:
                    bad(f"amount is not a number: {amount!r}")
                elif float(amount) < 0:
                    bad(f"amount is below zero: {amount}")
                elif len(amount.partition(".")[2]) > 2:
                    bad(f"amount has more than 2 decimals: {amount}")

                try:
                    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
                        raise ValueError
                    parsed = date.fromisoformat(day)
                except ValueError:
                    bad(f"not a real date (YYYY-MM-DD): {day!r}")
                else:
                    if parsed > today:
                        bad(f"date is in the future: {day}")
    except OSError as e:
        return [(None, f"cannot open {path}: {e.strerror}")]
    except csv.Error as e:
        problems.append((line, f"broken CSV ({e}); nothing from here on was checked"))
        return problems

    if not orders:
        problems.append((None, "there are no orders in the file"))
    return problems


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py orders.csv")
    problems = check(sys.argv[1])
    for line, message in problems:
        print(f"line {line}: {message}" if line else message)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
