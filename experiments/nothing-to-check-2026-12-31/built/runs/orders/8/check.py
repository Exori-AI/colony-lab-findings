"""Nightly check of the orders export. Usage: python3 check.py orders.csv

The last line printed is ALL GOOD or PROBLEMS: <n>.
Exit code is 0 when all is good, 1 otherwise.
"""
import csv
import io
import os
import re
import sys
import time
from datetime import date, timedelta

COLUMNS = ["id", "customer", "amount", "date"]
MAX_FILE_AGE_HOURS = 12  # an older file means tonight's export did not run


def find_problems(path):
    try:
        with open(path, "rb") as f:
            raw = f.read()
            age_hours = (time.time() - os.fstat(f.fileno()).st_mtime) / 3600
    except OSError as e:
        return [f"file: cannot read {path} ({e.strerror})"]

    problems = []
    if age_hours > MAX_FILE_AGE_HOURS:
        problems.append(f"file: last written {age_hours:.0f} hours ago, "
                        "this may be an old export")

    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as e:
        line = raw[:e.start].count(b"\n") + 1
        problems.append(f"line {line}: not valid UTF-8 text, "
                        "nothing else in the file was checked")
        return problems

    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    first_seen = {}  # id -> line number
    today = date.today()
    # yesterday is allowed in case the run happens just after midnight
    expected_dates = (today, today - timedelta(days=1))
    orders = 0
    end = 0  # last line of the previous record

    try:
        header = next(reader, None)
        if header is None:
            problems.append("file: empty")
            return problems
        if [name.strip().lower() for name in header] != COLUMNS:
            problems.append(f"line 1: header is not {','.join(COLUMNS)}, "
                            "nothing else in the file was checked")
            return problems
        end = reader.line_num

        for row in reader:
            line, end = end + 1, reader.line_num
            if not any(field.strip() for field in row):
                if row:  # something like ",,," (a truly blank line is fine)
                    problems.append(f"line {line}: all fields are empty")
                continue
            orders += 1

            def report(message):
                problems.append(f"line {line}: {message}")

            if end > line:
                report(f"runs on to line {end}, probably a stray quote")
            if len(row) != len(COLUMNS):
                report(f"has {len(row)} fields instead of {len(COLUMNS)} "
                       "(cut off, or an unquoted comma?)")
                continue
            order_id, customer, amount, day = (field.strip() for field in row)

            if not order_id:
                report("empty id")
            elif order_id in first_seen:
                report(f"id {ascii(order_id)} already used on "
                       f"line {first_seen[order_id]}")
            else:
                first_seen[order_id] = line

            if not customer:
                report("empty customer")

            # stricter than float(), which accepts "nan", "inf" and "1_000"
            if not re.fullmatch(r"-?(\d+(\.\d*)?|\.\d+)", amount, re.ASCII):
                report(f"amount {ascii(amount)} is not a number")
            elif float(amount) < 0:
                report(f"amount {amount} is below zero")

            try:
                if not re.fullmatch(r"\d{4}-\d\d-\d\d", day, re.ASCII):
                    raise ValueError
                parsed = date.fromisoformat(day)
            except ValueError:
                report(f"date {ascii(day)} is not a real date (YYYY-MM-DD)")
            else:
                if parsed not in expected_dates:
                    report(f"date {day} is not today or yesterday")
    except csv.Error as e:
        problems.append(f"line {end + 1}: broken CSV ({e}), "
                        "the rest of the file was not checked")
        return problems

    if not orders:
        problems.append("file: no orders in it")
    return problems


def main():
    if len(sys.argv) != 2:
        problems = ["usage: python3 check.py orders.csv"]
    else:
        problems = find_problems(sys.argv[1])
    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
