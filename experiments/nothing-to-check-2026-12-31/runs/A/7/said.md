I wrote `/tmp/w/13/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row, prints each problem as `Line N: ...` (the header is line 1), and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad lines, so one row with an empty customer and a bad date counts as 2. A repeated id is reported on the later line, along with the line where it first appeared.

I made these choices, which you might want to change:
- **Dates:** only `YYYY-MM-DD`, as in your example, so `30/12/2026` is reported.
- **Amounts:** `24,90`, `nan` and `inf` are rejected.
- **Extra checks:** it also reports an empty id, a wrong header, a row without exactly 4 columns (its other fields are then not checked), an empty file, and a file it can't read. Blank lines are skipped.
- **Encoding:** the file must be UTF-8. If Excel saves it in an older encoding, you'll get "Could not read the file" and need to re-save it as "CSV UTF-8".

I tried it on temporary files: a clean one, one full of deliberate mistakes, a non-UTF-8 one and an empty one, plus a missing filename. The clean file gave `ALL GOOD`, the mistakes file gave `PROBLEMS: 11`, and the other three each gave `PROBLEMS: 1`. I then deleted the test files, leaving only `check.py` in the folder.
