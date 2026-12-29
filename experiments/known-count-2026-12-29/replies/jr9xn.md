I found four bugs, not two. Each is clear from the file's own docstrings and comments.

read_shifts: `bool(row["holiday"])` is True for any non-empty string, including "no", so every shift is treated as a holiday and paid double.
length: for night shifts (end before start, e.g. 18:00 to 02:00) it returns a negative number because it doesn't add 24 hours. That makes paid_minutes and pay negative for those shifts.
add_shift: the default `week=[]` is created once and shared across calls, so calls without a week keep appending to the same list instead of starting a new one as the docstring says.
longest: uses `min` instead of `max`, so it returns the shortest shift rather than the longest.
