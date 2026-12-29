- `add_shift`: The default `week=[]` is a single list shared by every call that omits `week`, so separate weeks accumulate into one list.
- `longest`: Uses `min` where it should use `max`, so it returns the shortest shift.
- `length`: For night shifts (end earlier than start) it returns a negative value, e.g. 18:00-02:00 gives -960 instead of 480. This makes `paid_minutes` and `pay` negative for those shifts, and `longest` is also wrong for them. It needs to add 24 hours when the shift crosses midnight, including the case where the end is exactly `00:00`.
- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so "no", "false" or "0" all mark the shift as a holiday and double its pay. It should compare against "yes".
- `paid_minutes`: The check `total > 6 * 60` should be `>=`, since the docstring says the break applies to shifts of six hours or more. A shift of exactly six hours currently gets no unpaid break.

I did not modify the file or write any other files.
