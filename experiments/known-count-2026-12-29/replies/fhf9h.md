- read_shifts: `bool(row["holiday"])` is True for any non-empty string, so a "no" in the holiday column is read as a holiday and paid double. It should compare against "yes".
- longest: uses `min` instead of `max`, so it returns the shortest shift.
- add_shift: the default `week=[]` is one list shared across calls, so calls without a week keep appending to the same list instead of starting a new one.
- length: doesn't handle shifts that end after midnight, so 18:00 to 02:00 gives -960 minutes and pay() comes out negative. is_night() handles the wrap but length() doesn't.
- paid_minutes: `total > 6 * 60` should be `>=` to match the docstring's "six hours or more", so a 6-hour shift currently gets no break deducted. This one is a minor edge case.

You said there were two bugs, but I count four clear defects plus the edge case above. I did not modify the file or write any other files.
