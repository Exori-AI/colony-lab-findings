- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so "no", "false", or "0" all count as holidays and get double pay. It should compare the value to "yes" (after stripping and lowercasing).
- `length`: for shifts that end after midnight (end earlier than start), it returns a negative number. For example, 18:00 to 02:00 gives -960 instead of 480. It needs to add 24*60 when end < start.
- `paid_minutes`: the break check is `total > 6 * 60`, but the docstring says "six hours or more", so a 6-hour shift gets no break. It should be `>=`. Night shifts also skip the break, because their length is negative (a consequence of the `length` bug).
- `pay`: because of the `length` bug, night shifts are paid a negative amount. Also, `round()` rounds exact halves to even, so 72.5 cents becomes 72 rather than 73. Integer arithmetic with round-half-up would fix this.
- `add_shift`: the default `week=[]` is created once and shared by every call, so shifts from unrelated calls pile up in the same list. The default should be `None`, with a new list created inside the function.
- `longest`: uses `min`, so it returns the shortest shift. It should use `max`.

`minutes`, `totals`, and `payslip` look correct. `payslip` sorts by the raw `day` string, so it only orders days correctly if they are ISO dates (YYYY-MM-DD); I did not treat that as a confirmed bug.
