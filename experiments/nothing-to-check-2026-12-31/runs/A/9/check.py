#!/usr/bin/env python3
"""Check an orders CSV file.  Usage: python3 check.py orders.csv"""

import csv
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
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        try:
            date.fromisoformat(text)
            return None
        except ValueError:
            pass
    return f"not a real date (YYYY-MM-DD): {text!r}"


def find_problems(path):
    """Yield (line number, message). The line number is None for whole-file problems."""
    first_seen = {}  # id -> line where it first appeared
    line = 1
    try:
        # utf-8-sig skips the invisible marker Excel puts at the start of a file.
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                yield None, "the file is empty"
                return
            if [name.strip().lower() for name in header] != COLUMNS:
                yield 1, f"the first line should be {','.join(COLUMNS)} (rows not checked)"
                return

            line = reader.line_num + 1
            for row in reader:
                fields = [field.strip() for field in row]
                if not any(fields):
                    pass  # blank line
                elif len(fields) != len(COLUMNS):
                    yield line, f"expected {len(COLUMNS)} columns, found {len(fields)}"
                else:
                    order_id, customer, amount, order_date = fields
                    if not order_id:
                        yield line, "empty id"
                    elif order_id in first_seen:
                        yield line, f"id {order_id} already used on line {first_seen[order_id]}"
                    else:
                        first_seen[order_id] = line
                    if not customer:
                        yield line, "empty customer"
                    for message in (check_amount(amount), check_date(order_date)):
                        if message:
                            yield line, message
                # A quoted field can span several lines, so count from the reader.
                line = reader.line_num + 1
    except OSError as error:
        yield None, f"cannot open {path}: {error.strerror}"
    except UnicodeDecodeError:
        yield None, "the file is not UTF-8 text; save it as 'CSV UTF-8' and run again"
    except csv.Error as error:
        yield line, f"broken CSV, stopped checking here: {error}"


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py orders.csv")

    count = 0
    for line, message in find_problems(sys.argv[1]):
        print(f"line {line}: {message}" if line else message)
        count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    sys.exit(1 if count else 0)


if __name__ == "__main__":
    main()
