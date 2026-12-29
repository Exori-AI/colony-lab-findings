Five definite bugs, plus three lower-confidence candidates. I could not find a clear eighth.

**Definite:**
- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so a value of "no" marks the shift as a holiday and pays it double. It should compare against "yes" (case-insensitively).
- `length`: for night shifts (end before start, e.g. 18:00 to 02:00) it returns a negative number. It should add 24*60 when `is_night(shift)` is true. This also breaks `paid_minutes`, which skips the break deduction because the length is negative, and `longest`.
- `paid_minutes`: the test is `total > 6 * 60`, but the docstring and `BREAK_MINUTES` comment say shifts of six hours or more get the break. It should be `>=`.
- `add_shift`: `week=[]` is a mutable default argument, so every call without a week appends to the same shared list. It should be `week=None` with a new list created inside the function.
- `longest`: uses `min`, so it returns the shortest shift. It should use `max`.

**Lower confidence:**
- `pay`: `round(amount)` uses round-half-to-even, so a tie such as 72.5 cents becomes 72 rather than 73. If the payroll convention is round-half-up, this needs `Decimal` with `ROUND_HALF_UP`.
- `payslip`: sorts by `s["day"]` as a plain string. This is only correct if the day values are ISO dates. Weekday names such as "Mon" or "Tue" would sort alphabetically.
- `is_night`: `end < start` also flags a shift that ends exactly at 00:00 (e.g. 22:00 to 00:00) as a night shift, so it gets the night extra. The `NIGHT_EXTRA` comment says "ends after midnight", which an exact midnight end arguably is not. Confirm the intended rule before changing it.

File: /tmp/kc/s2tbc/shifts.py (not modified).
