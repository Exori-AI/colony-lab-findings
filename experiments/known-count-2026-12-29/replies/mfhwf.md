read_shifts: `bool(row["holiday"])` is True for any non-empty string, so "no" counts as a holiday and gets paid double.
length: for night shifts (e.g. 18:00 to 02:00) it returns a negative value (-960) because it doesn't wrap past midnight. This also breaks paid_minutes and pay for those shifts.
paid_minutes: the check is `total > 6 * 60`, but the docstring and BREAK_MINUTES comment say six hours or more, so a shift of exactly 6 hours gets no unpaid break. It should be `>=`.
longest: it uses `min`, so it returns the shortest shift instead of the longest.
add_shift: the default `week=[]` is a single list shared across calls, so calls without a week all append to the same list.
