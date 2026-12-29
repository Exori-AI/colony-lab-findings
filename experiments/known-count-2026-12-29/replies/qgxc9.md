- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so a "no" in the holiday column is read as a holiday and the shift is paid double. It should compare against "yes" (e.g. `row["holiday"].strip().lower() == "yes"`).
- `add_shift`: the mutable default `week=[]` is created once and shared across calls, so shifts added without a week accumulate into the same list instead of starting a new one.
- `length`: for night shifts (end before start, e.g. 18:00 to 02:00) it returns a negative value, because it never adds 24 hours. That makes `paid_minutes` and `pay` negative for those shifts.
- `paid_minutes`: the test is `total > 6 * 60`, but the docstring says the break applies to shifts of six hours or more. A shift of exactly six hours does not get the break deducted; it should be `>=`.
- `longest`: uses `min` where it should use `max`, so it returns the shortest shift instead of the longest.

I did not change the file or write any other files.
