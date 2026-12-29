I found four bugs, not two. Each one is clear from reading the code; I did not run it.

- `add_shift`: the default `week=[]` is a single list shared across calls, so calls without a week keep adding to the same list. The docstring says a call without a week starts a new one.
- `longest`: uses `min` instead of `max`, so it returns the shortest shift.
- `length`: for night shifts (e.g. 18:00 to 02:00) it returns `end - start`, which is negative (-960 here) because it doesn't add 24 hours. That makes `paid_minutes` and `pay` negative for every night shift, even though `is_night` and `NIGHT_EXTRA` assume they wrap past midnight.
- `read_shifts`: `bool(row["holiday"])` is true for any non-empty string, so `"no"` becomes `True` and every shift is paid double. It needs to compare against `"yes"`.

The file is unchanged and I wrote no files.
