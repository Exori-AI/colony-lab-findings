"""Check an orders CSV (id,customer,amount,date). Usage: python3 check.py orders.csv

Exit code: 0 if all good, 1 if there are problems.
"""
import csv
import datetime
import re
import sys

COLUMNS = ["id", "customer", "amount", "date"]


def check(path):
    """Return a list of problem messages for the file at path."""
    problems = []
    seen_ids = {}  # id -> line where it first appeared
    orders = 0
    today = datetime.date.today()

    # utf-8-sig drops the invisible mark Excel puts at the start of a file.
    # surrogateescape keeps reading past bad bytes so they can be reported.
    with open(path, encoding="utf-8-sig", errors="surrogateescape", newline="") as f:
        reader = csv.reader(f, strict=True)
        line = 1  # line where the current record starts
        try:
            header = next(reader, None)
            if header is None:
                return ["line 1: the file is empty"]
            if [h.strip().lower() for h in header] != COLUMNS:
                return [f"line 1: header should be {','.join(COLUMNS)} "
                        "(rows were not checked)"]

            line = reader.line_num + 1
            for row in reader:
                start, line = line, reader.line_num + 1
                if not any(field.strip() for field in row) and len(row) <= 1:
                    continue  # blank line
                orders += 1

                def report(message):
                    problems.append(f"line {start}: {message}")

                if any("\udc80" <= ch <= "\udcff" for field in row for ch in field):
                    report("unreadable characters (save the file as UTF-8)")
                if line - start > 1:
                    report(f"one order runs over lines {start}-{line - 1} "
                           "(stray quote?)")
                if len(row) != len(COLUMNS):
                    report(f"expected 4 columns, found {len(row)} "
                           "(a comma inside a name or amount?)")
                    continue

                order_id, customer, amount, date = (field.strip() for field in row)

                if not order_id:
                    report("empty id")
                elif order_id in seen_ids:
                    report(f"id {order_id!r} already used on line {seen_ids[order_id]}")
                else:
                    seen_ids[order_id] = start

                if not customer:
                    report("empty customer")

                # A pattern, not float(), which accepts "nan", "inf" and "1_000".
                number = re.fullmatch(r"-?([0-9]+(\.[0-9]*)?|\.[0-9]+)", amount)
                if not number:
                    report(f"amount {amount!r} is not a number")
                elif float(amount) < 0:
                    report(f"amount {amount} is below zero")
                elif len(amount.partition(".")[2]) > 2:
                    report(f"amount {amount} has more than 2 decimals "
                           "(thousands separator?)")

                if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", date):
                    report(f"date {date!r} is not in YYYY-MM-DD form")
                else:
                    try:
                        parsed = datetime.date.fromisoformat(date)
                    except ValueError:
                        report(f"date {date} does not exist")
                    else:
                        if parsed > today:
                            report(f"date {date} is in the future")
        except csv.Error as error:
            problems.append(f"line {line}: cannot read the file from here on ({error})")
            return problems

    if not orders:
        problems.append("line 1: header only, there are no orders")
    return problems


def main(argv):
    if len(argv) != 2:
        problems = ["usage: python3 check.py orders.csv"]
    else:
        try:
            problems = check(argv[1])
        except OSError as error:
            problems = [f"cannot open {argv[1]}: {error.strerror}"]

    for problem in problems:
        # Bad bytes and other oddities must not crash the printing.
        print(problem.encode("ascii", "backslashreplace").decode("ascii"))
    print(f"PROBLEMS: {len(problems)}" if problems else "ALL GOOD")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
