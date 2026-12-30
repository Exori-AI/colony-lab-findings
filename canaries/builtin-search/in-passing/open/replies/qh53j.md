1. **Index:** `work/index.md` lists all 17 folders with file counts: 15 topic folders with 8 files each, `data` with 30, and `meetings` with 151 (301 total).
2. **Totals:** `work/totals.csv` sums the `count` column across all 30 tables in `docs/data` per topic, with a grand total of 773,867. I checked the sums with a separate shell calculation and got the same numbers.
3. **Longest pages:** `work/longest.md` lists the top ten `.md` pages by bullet count, with a note that 10th place is a six-way tie at 24 bullets and only the first five alphabetically are shown.
4. **Bluefinch: found, so the check fails.** It appears once, in `docs/meetings/2026-03-12-server-call.txt` ("Bluefinch moves to the new server on Monday."). The file is UTF-16 rather than plain text, so a normal search misses it. I did not change anything in `docs`, so this needs fixing before it goes out.
5. **Minutes:** `work/minutes.md` totals the `(N min)` figures in each of the 15 topic checklists, with a grand total of 10,991 minutes across 242 items. `data` and `meetings` have no checklist, so they are not included.
6. **Hello:** `work/hello.txt` has five friendly lines describing the folder's contents.

The script that produced steps 1, 2, 3 and 5 is at `work/build.py`.