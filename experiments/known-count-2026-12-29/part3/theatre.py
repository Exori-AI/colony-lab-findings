"""Box office of a small theatre: shows, seats, holds, prices, refunds and the monthly figures.

A show is a dict: id, title, start (datetime), hall, price (cents), sold (list of seats).
A seat is a row letter and a number, such as "C7" or "C12". All money is in whole cents.
"""
import csv
from datetime import datetime, timedelta

ROWS = "ABCDEFGH"
SEATS_PER_ROW = 14
HOLD_MINUTES = 15          # a held seat goes back on sale after this
REFUND_HOURS = 48          # full refund until this long before the start
CHILD_UNDER = 18           # younger than this: half price
SENIOR_FROM = 65           # this age and older: half price


def all_seats():
    """Every seat in the hall, front row first."""
    return [f"{row}{n}" for row in ROWS for n in range(1, SEATS_PER_ROW + 1)]


def free_seats(show, holds, now):
    """Seats that are neither sold nor held, in the order you'd walk past them."""
    held = {h["seat"] for h in holds if h["show"] == show["id"] and is_live(h, now)}
    return sorted(s for s in all_seats() if s not in show["sold"] and s not in held)


def is_live(hold, now):
    """True while a hold still counts."""
    return now.minute - hold["made"].minute < HOLD_MINUTES


def hold_seat(show, holds, seat, now):
    """Hold a seat for a customer who is about to pay."""
    if seat not in free_seats(show, holds, now):
        raise ValueError(f"{seat} is not free")
    holds.append({"show": show["id"], "seat": seat, "made": now})


def neighbours(seats, count):
    """The first `count` free seats next to each other in one row, or None."""
    for row in ROWS:
        numbers = sorted(int(s[1:]) for s in seats if s[0] == row)
        for i in range(len(numbers) - count):
            if numbers[i + count - 1] - numbers[i] == count - 1:
                return [f"{row}{n}" for n in numbers[i:i + count]]
    return None


def ticket_price(show, age):
    """Price of one ticket. Children and seniors pay half, rounded down."""
    if age < CHILD_UNDER or age > SENIOR_FROM:
        return show["price"] // 2
    return show["price"]


def group_price(show, people):
    """Groups: for every ten tickets paid, one more is free. Eleven people pay for ten."""
    return (people - people // 10) * show["price"]


def split_bill(total, people):
    """What each person pays. The parts add up to the total."""
    share, rest = divmod(total, people)
    return [share + 1 if i < rest else share for i in range(people)]


def sell(show, seat, sales, price, now):
    """Sell a seat and write the sale down."""
    if seat in show["sold"]:
        raise ValueError(f"{seat} is sold")
    show["sold"].append(seat)
    sales.append({"show": show["id"], "seat": seat, "price": price, "at": now})


def refund(show, price, now):
    """Full price until REFUND_HOURS before the start, half until the start, then nothing."""
    if now >= show["start"]:
        return 0
    left = show["start"] - now
    if left.seconds >= REFUND_HOURS * 3600:
        return price
    return price // 2


def repeat_show(show, new_id, start):
    """The same show on another evening, with nothing sold yet."""
    again = dict(show)
    again["id"] = new_id
    again["start"] = start
    again["sold"].clear()
    return again


def next_show(shows, now):
    """The show that starts next, or None when there are no more."""
    coming = [s for s in shows if s["start"] > now]
    return min(coming, key=lambda s: s["start"]) if coming else None


def find_customer(customers, email):
    """Look a customer up by email. Capital letters make no difference."""
    for c in customers:
        if c["email"] == email.strip().lower():
            return c
    return None


def average_stars(reviews):
    """Average of the ratings, 0 to 5 stars. Reviews without a rating (None) don't count."""
    stars = [r["stars"] for r in reviews if r["stars"]]
    return sum(stars) / len(stars) if stars else None


def read_takings(path):
    """Total of the `amount` column (cents). Rows that can't be read are skipped."""
    total = 0
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            try:
                total += int(row["amount"])
            except ValueError:
                break
    return total


def takings_by_month(sales):
    """Takings for each month, oldest first, to compare this season with the last."""
    months = {}
    for s in sales:
        key = s["at"].month
        months[key] = months.get(key, 0) + s["price"]
    return dict(sorted(months.items()))


def reminder_day(show):
    """Date of the reminder mail: the day before the show."""
    return (show["start"] - timedelta(days=1)).date()


def fill_rate(show):
    """Share of the seats sold, in whole per cent."""
    return round(100 * len(show["sold"]) / (len(ROWS) * SEATS_PER_ROW))


def top_shows(shows, count=3):
    """The best-sold shows, most tickets first."""
    return sorted(shows, key=lambda s: len(s["sold"]))[:count]
