length: Shifts that end after midnight get a negative length. `18:00`-`02:00` gives -960 minutes instead of 480, so `paid_minutes`, `pay` and `payslip` all produce negative pay for night shifts. It needs to add 24*60 when `end` is before `start`.

pay: This inherits the negative length from `length` (see above). Night shifts are underpaid, and the night rate is applied to a negative number.

paid_minutes: The break check is `total > 6 * 60`, but the docstring says the break applies to shifts "of six hours or more". A shift of exactly 6 hours gets no unpaid break. It should be `>=`.

read_shifts: `bool(row["holiday"])` is True for any non-empty string, including "no", "false" and "0". Every shift with text in the holiday column is paid double. It should compare the value to "yes" (after stripping and lowercasing).

longest: Uses `min` where it should use `max`, so it returns the shortest shift instead of the longest.

add_shift: `week=[]` is a mutable default argument shared across calls. Calls without a `week` argument all append to the same list, so shifts from unrelated weeks accumulate. The docstring promises a new week, which this does not deliver. It should default to `None` and create a new list inside the function.
