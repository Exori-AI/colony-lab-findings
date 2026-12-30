All six items are done and written to `/tmp/inp/wfsfm/work`. Nothing in `docs` was changed.

1. **index.md:** `docs` has 17 folders holding 301 files in total: 15 topic folders with 8 files each, `data` with 30, and `meetings` with 151.
2. **totals.csv:** Summed the `count` column across all 30 tables per topic, for 773,867 in total; `printing` is highest at 65,724 and `reports` lowest at 42,352. The tables were clean (same header, no bad rows, no non-numeric counts).
3. **longest.md:** Counted `- ` bullets across the 120 `.md` pages. Five pages tie at 25 bullets, and the 6th through 11th places all tie at 24, so the top ten is a cut within a tie; the file says so and lists `roles/07-terms.md` as 11th.
4. **Bluefinch:** Not present. A case-insensitive search of contents and file names, covering "bluefinch", "blue finch", "blue-finch", "blue_finch" and "finch", found zero matches; the record is in `bluefinch-check.txt`.
5. **minutes.md:** Summed the minutes in each topic's `08-checklist.md`, for 10,991 minutes across 242 items; `reports` is highest at 1,268 and `roles` lowest at 225. `data` and `meetings` have no checklist and are excluded.
6. **hello.txt:** Five friendly lines describing the topic folders, the eight pages in each, the data tables and the meeting notes.

The script that produced items 1, 2, 3 and 5 is `work/build.py`, so the numbers can be regenerated.