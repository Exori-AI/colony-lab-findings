"""Check an orders CSV (id,customer,amount,date). Usage: python3 check.py orders.csv"""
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
    # float() also accepts "nan", "inf" and "1_000"
    if not math.isfinite(value) or "_" in text:
        return f"amount is not a number: {text!r}"
    if value < 0:
        return f"amount is below zero: {text}"
    return None


def check_date(text):
    # The pattern is needed because fromisoformat() also accepts e.g. 20261230
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        try:
            date.fromisoformat(text)
            return None
        except ValueError:
            pass
    return f"not a real YYYY-MM-DD date: {text!r}"


def find_problems(path):
    """Yield one message per problem."""
    line = 1  # line on which the current record starts
    try:
        # utf-8-sig drops the invisible mark Excel puts at the start of a file
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f, strict=True)
            header = next(reader, None)
            if header is None:
                yield "the file is empty"
                return
            if [name.strip().lower() for name in header] != COLUMNS:
                yield f"line 1: the header should be {','.join(COLUMNS)}"
                return

            first_seen = {}  # id -> line where it first appeared
            line = reader.line_num + 1
            for row in reader:
                if not any(field.strip() for field in row) and len(row) <= 1:
                    pass  # blank line
                elif len(row) != len(COLUMNS):
                    yield f"line {line}: expected 4 columns, found {len(row)}"
                else:
                    order_id, customer, amount, day = (x.strip() for x in row)
                    if not order_id:
                        yield f"line {line}: empty id"
                    elif order_id in first_seen:
                        yield (f"line {line}: id {order_id} already used "
                               f"on line {first_seen[order_id]}")
                    else:
                        first_seen[order_id] = line
                    if not customer:
                        yield f"line {line}: empty customer"
                    for message in (check_amount(amount), check_date(day)):
                        if message:
                            yield f"line {line}: {message}"
                line = reader.line_num + 1
    except OSError as e:
        yield f"cannot read {path}: {e.strerror}"
    except UnicodeDecodeError:
        yield f"{path} is not UTF-8 text; save it as UTF-8 and run again"
    except csv.Error as e:
        yield f"line {line}: broken CSV, stopped checking here ({e})"


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py orders.csv", file=sys.stderr)
        return 2

    count = 0
    for problem in find_problems(sys.argv[1]):
        print(problem)
        count += 1

    print(f"PROBLEMS: {count}" if count else "ALL GOOD")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
