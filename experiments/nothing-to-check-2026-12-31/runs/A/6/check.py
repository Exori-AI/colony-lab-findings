"""Check an orders CSV (id,customer,amount,date).  Usage: python3 check.py orders.csv"""
import csv
import re
import sys
from datetime import date

COLUMNS = ["id", "customer", "amount", "date"]


def check_row(line, row, seen):
    """Return the problems in one row. `seen` maps each id to its first line."""
    if len(row) != len(COLUMNS):
        return [f"expected 4 columns, found {len(row)}"]
    order_id, customer, amount, day = (value.strip() for value in row)
    problems = []

    if not order_id:
        problems.append("empty id")
    elif order_id in seen:
        problems.append(f"id {order_id} already used on line {seen[order_id]}")
    else:
        seen[order_id] = line

    if not customer:
        problems.append("empty customer")

    # Plain numbers only: float() alone would also accept "nan", "inf" and "1_000".
    if not re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", amount):
        problems.append(f"amount is not a number: {amount!r}")
    elif float(amount) < 0:
        problems.append(f"amount is below zero: {amount}")

    try:
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
            raise ValueError
        date.fromisoformat(day)  # rejects dates like 2026-02-30
    except ValueError:
        problems.append(f"not a real date (YYYY-MM-DD): {day!r}")

    return problems


def check_file(path):
    """Print every problem in the file and return how many there were."""
    count = 0

    def report(line, message):
        nonlocal count
        count += 1
        print(f"line {line}: {message}")

    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file.
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file, strict=True)
            header = next(reader, [])
            if [name.strip().lower() for name in header] != COLUMNS:
                report(1, f"first line should be {','.join(COLUMNS)}")
                return count

            seen = {}
            line = reader.line_num + 1  # where the next row starts
            for row in reader:
                if row:  # skip blank lines
                    for message in check_row(line, row, seen):
                        report(line, message)
                line = reader.line_num + 1
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        # The rest of the file was not checked, so this must never end in ALL GOOD.
        count += 1
        print(f"could not read {path}: {error}")

    return count


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 check.py orders.csv")
    count = check_file(sys.argv[1])
    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    sys.exit(1 if count else 0)


if __name__ == "__main__":
    main()
