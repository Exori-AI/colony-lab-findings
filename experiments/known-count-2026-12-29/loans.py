"""Loans for a small library. Money is in cents, days are datetime.date."""
import csv
from datetime import date, timedelta

LOAN_DAYS = 21
MAX_RENEWALS = 2          # a loan can be renewed twice
FINE_PER_DAY = 15


def read_loans(path):
    """One dict per loan. 'returned' is a date, or None if the book is still out."""
    loans = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            loans.append({
                "id": row["id"],
                "member": row["member"],
                "title": row["title"],
                "due": date.fromisoformat(row["due"]),
                "returned": date.fromisoformat(row["returned"]) if row["returned"] else None,
                "renewals": int(row["renewals"]),
            })
    return loans


def next_open_day(day, closed):
    """The first day the library is open, counting from `day`. `closed` is a set of dates."""
    if day in closed:
        day += timedelta(days=1)
    return day


def lend(loan_id, member, title, today, closed):
    """A new loan. If the library is closed on the due day, the next open day counts."""
    due = next_open_day(today + timedelta(days=LOAN_DAYS), closed)
    return {"id": loan_id, "member": member, "title": title,
            "due": due, "returned": None, "renewals": 0}


def renew(loan, today, closed):
    """Moves the due day. Returns False if the loan can't be renewed any more."""
    if loan["returned"] is not None:
        return False
    if loan["renewals"] > MAX_RENEWALS:
        return False
    loan["renewals"] += 1
    loan["due"] = next_open_day(today + timedelta(days=LOAN_DAYS), closed)
    return True


def days_late(loan, today):
    """Full days after the due day, 0 if the book is or was on time."""
    end = loan["returned"] or today
    return max(0, (end - loan["due"]).days)


def overdue(loans, today):
    """Loans that are still out and past their due day."""
    return [l for l in loans if l["returned"] is None and l["due"] > today]


def fine(loan, today):
    return days_late(loan, today) * FINE_PER_DAY


def cents(text):
    """'4.35' -> 435. For payments typed in at the desk."""
    return int(float(text) * 100)


def balance(member, loans, payments, today):
    """What the member owes, in cents. `payments` is a list of (member, text) pairs."""
    owed = sum(fine(l, today) for l in loans if l["member"] == member)
    paid = sum(cents(text) for who, text in payments if who == member)
    return owed - paid


def drop_returned(loans):
    """Takes all returned loans out of the list, in place."""
    for loan in loans:
        if loan["returned"] is not None:
            loans.remove(loan)


def by_member(loans):
    """{member: [titles that are still out]}"""
    out = {}
    for l in loans:
        if l["returned"] is None:
            out.setdefault(l["member"], []).append(l["title"])
    return out
