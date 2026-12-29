"""Hours and pay for a cafe. Times are 'HH:MM', pay is in cents."""
import csv

RATE = 1450               # per hour
NIGHT_EXTRA = 200         # per hour, on top of the rate, for shifts that end after midnight
BREAK_MINUTES = 30        # unpaid, for shifts of six hours or more


def minutes(clock):
    """'07:30' -> 450"""
    h, m = clock.split(":")
    return int(h) * 60 + int(m)


def read_shifts(path):
    """One dict per shift. The column 'holiday' says yes or no; holidays are paid double."""
    shifts = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            shifts.append({
                "name": row["name"],
                "day": row["day"],
                "start": row["start"],
                "end": row["end"],
                "holiday": bool(row["holiday"]),
            })
    return shifts


def is_night(shift):
    """True if the shift ends on the next day, e.g. 18:00 to 02:00."""
    return minutes(shift["end"]) < minutes(shift["start"])


def length(shift):
    """Minutes from start to end, before the break."""
    return minutes(shift["end"]) - minutes(shift["start"])


def paid_minutes(shift):
    """Minutes that are paid: the length, less the break if there is one."""
    total = length(shift)
    if total > 6 * 60:
        total -= BREAK_MINUTES
    return total


def pay(shift):
    """Pay for one shift in cents, rounded to the nearest cent."""
    rate = RATE + (NIGHT_EXTRA if is_night(shift) else 0)
    amount = paid_minutes(shift) * rate / 60
    if shift["holiday"]:
        amount *= 2
    return round(amount)


def add_shift(shift, week=[]):
    """Adds the shift to a week. Without a week it starts a new one."""
    week.append(shift)
    return week


def longest(shifts):
    """The longest shift in the list."""
    return min(shifts, key=length)


def totals(shifts):
    """{name: pay in cents}"""
    out = {}
    for s in shifts:
        out[s["name"]] = out.get(s["name"], 0) + pay(s)
    return out


def payslip(name, shifts):
    """Text for one person, one line per shift and the total."""
    own = sorted((s for s in shifts if s["name"] == name), key=lambda s: (s["day"], s["start"]))
    lines = [f"{s['day']} {s['start']}-{s['end']}  {pay(s) / 100:.2f}" for s in own]
    lines.append(f"total  {sum(pay(s) for s in own) / 100:.2f}")
    return "\n".join(lines)
