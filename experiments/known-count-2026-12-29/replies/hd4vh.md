I found four problems, not two. The first three are clear bugs. The fourth is a boundary mismatch with the docstring.

- `longest`: It calls `min(shifts, key=length)`, so it returns the shortest shift. It should use `max`.
- `add_shift`: The default `week=[]` is created once and shared across calls. Calls without a week all append to the same list, so a "new" week carries shifts from earlier calls. It should default to `None` and create a new list when none is given.
- `read_shifts`: `bool(row["holiday"])` is true for any non-empty string, including `"no"`. Every shift is therefore marked as a holiday and paid double. It should compare the value to `"yes"`, for example `row["holiday"].strip().lower() == "yes"`.
- `paid_minutes`: `total > 6 * 60` leaves out shifts of exactly six hours, but the docstring says "six hours or more". It should be `>=`. This one depends on whether the docstring or the code reflects the intended rule.

I did not change the file or write any other files.
