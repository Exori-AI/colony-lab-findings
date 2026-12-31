I wrote `/tmp/w/19/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row and prints each problem as `Line N: ...`, ending with `ALL GOOD` or `PROBLEMS: N`. N counts problems, not bad lines, so one line with an empty customer and a bad date counts as 2.

I tried it on temporary files containing good rows and deliberately broken ones, plus empty, non-UTF-8 and missing files. It reported what I expected, and I deleted the test files afterwards.

Choices I made that you might want to change:
- **Extra checks:** it also reports an empty id and a line without exactly 4 columns (for example, `24,90` typed as an amount).
- **Dates:** they must be written like `2026-12-30`, so `30/12/2026` is reported.
- **Header and blank lines:** an `id,customer,amount,date` header line is skipped if present, as are blank lines.
- **Files it can't check:** if the file is missing, has no orders or isn't UTF-8, the last line is `COULD NOT CHECK: ...` with the reason. If you export from Excel, choose "CSV UTF-8", or names with accents may trigger this.
