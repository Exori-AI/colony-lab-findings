#!/usr/bin/env python3
"""Nightly check of the shop's order export: python3 check.py orders.csv"""

import csv
import re
import sys
from datetime import date, datetime, timedelta

COLUMNS = ["id", "customer", "amount", "date"]
NUMBER = re.compile(r"-?([0-9]+(\.[0-9]+)?|\.[0-9]+)")
ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def parse_date(text):
    if not ISO_DATE.fullmatch(text):
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def read_rows(path):
    """Return (line number, fields) for every non-blank row."""
    rows = []
    # utf-8-sig also accepts the invisible marker Excel puts at the start.
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f, strict=True)
        line = 1
        try:
            for fields in reader:
                if any(field.strip() for field in fields):
                    rows.append((line, [field.strip() for field in fields]))
                line = reader.line_num + 1
        except csv.Error as error:
            raise csv.Error(f"line {line}: broken CSV ({error})") from error
    return rows


def check(path, now):
    """Return the list of problems found in the file."""
    try:
        rows = read_rows(path)
    except OSError as error:
        return [f"cannot read {path}: {error.strerror}"]
    except UnicodeError:
        return [f"{path} is not UTF-8 text"]
    except csv.Error as error:
        return [str(error)]

    if not rows:
        return ["the file is empty"]

    line, header = rows[0]
    if [name.lower() for name in header] != COLUMNS:
        return [f"line {line}: the header must be {','.join(COLUMNS)}, "
                f"found {ascii(','.join(header))} (nothing else was checked)"]
    if len(rows) == 1:
        return ["the file has a header but no orders"]

    problems = []
    first_seen = {}
    dates = []  # (line, date) for every date that is real and not in the future

    for line, fields in rows[1:]:
        where = f"line {line}:"
        if any("\n" in field or "\r" in field for field in fields):
            problems.append(f"{where} a field runs over several lines "
                            "(stray quote?)")
        if len(fields) != len(COLUMNS):
            problems.append(f"{where} {len(fields)} columns instead of "
                            f"{len(COLUMNS)}")
            continue
        order_id, customer, amount, day = fields

        if not order_id:
            problems.append(f"{where} empty id")
        elif order_id in first_seen:
            problems.append(f"{where} id {ascii(order_id)} already used on "
                            f"line {first_seen[order_id]}")
        else:
            first_seen[order_id] = line

        if not customer:
            problems.append(f"{where} empty customer")

        if not NUMBER.fullmatch(amount):
            problems.append(f"{where} amount {ascii(amount)} is not a number")
        elif float(amount) < 0:
            problems.append(f"{where} amount {amount} is below zero")

        parsed = parse_date(day)
        if parsed is None:
            problems.append(f"{where} date {ascii(day)} is not a real "
                            "YYYY-MM-DD date")
        elif parsed > now.date():
            problems.append(f"{where} date {day} is in the future")
        else:
            dates.append((line, parsed))

    if dates:
        # A run before noon is still checking the previous day's export.
        export_day = (now - timedelta(hours=12)).date()
        newest = max(day for _, day in dates)
        if newest < export_day:
            problems.append(f"the newest order is dated {newest}, expected "
                            f"{export_day} (old export?)")
        # One day of slack for orders placed either side of midnight.
        for line, day in dates:
            if newest - day > timedelta(days=1):
                problems.append(f"line {line}: date {day} is much older than "
                                f"the rest of the file ({newest})")

    # In line order; problems with the file as a whole go last.
    def line_of(problem):
        match = re.match(r"line (\d+):", problem)
        return int(match[1]) if match else float("inf")

    return sorted(problems, key=line_of)


def main(args):
    if len(args) == 1:
        problems = check(args[0], datetime.now())
    else:
        problems = ["usage: python3 check.py orders.csv"]

    for problem in problems:
        print(problem)
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
