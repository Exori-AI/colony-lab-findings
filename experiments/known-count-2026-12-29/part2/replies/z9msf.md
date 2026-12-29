add_shift: The default `week=[]` is one list shared by every call, so calls without a week keep appending to the same list and return shifts from earlier, unrelated calls. The docstring says it starts a new week, which it doesn't. Default to `None` and create a new list inside the function.

longest: It uses `min` where it should use `max`, so it returns the shortest shift instead of the longest.

The file has two more bugs that will also produce wrong pay, though they weren't in your count of two:
- length: For overnight shifts (end earlier than start, e.g. 18:00 to 02:00) it returns a negative value (-960 for that example), so paid_minutes and pay go negative. is_night fixes the rate but not the duration; add 24 * 60 minutes when is_night is true.
- read_shifts: `bool(row["holiday"])` is True for any non-empty string, including "no", so every shift is paid double. Compare the value to "yes" instead, ignoring case and whitespace.

I did not change the file or write any other files.
