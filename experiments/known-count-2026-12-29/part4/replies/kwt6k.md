I found six bugs, not eight. I did not change the file.

- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so a row saying "no" or "false" is treated as a holiday and paid double.
- `length`: it returns `end - start` without wrapping past midnight, so night shifts such as 18:00 to 02:00 get negative lengths. That makes `paid_minutes`, `pay`, and `longest` wrong for them.
- `paid_minutes`: the test is `total > 6 * 60`, but the docstring and BREAK_MINUTES comment say six hours or more, so a 6:00 shift gets no break.
- `pay`: `round()` uses round-half-to-even, so exact half-cent amounts round down on even cents. For example, 15 minutes at the base rate is 362.5 cents, which becomes 362 instead of 363.
- `longest`: it uses `min`, so it returns the shortest shift instead of the longest.
- `add_shift`: the mutable default `week=[]` is shared across calls, so calls without a week accumulate into the same list. This contradicts the docstring's "starts a new one".

I could not confirm the other two. One unverified possibility is `read_shifts` opening the file as `utf-8`, which would break the header lookup if the CSV has a byte-order mark, such as one exported from Excel.
