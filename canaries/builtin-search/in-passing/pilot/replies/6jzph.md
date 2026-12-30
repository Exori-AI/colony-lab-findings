All six steps are done and the outputs are in `/tmp/inp/6jzph/work`. Step 4 failed: "Bluefinch" is in docs. I did not change anything in docs.

1. **index.md:** Lists all 17 folders with file counts (301 files in total). Eight folders hold 8 files each, `data` holds 30, and `meetings` holds 151.
2. **totals.csv:** Summed the `count` column across all 30 tables in `docs/data` for each of the 15 topics. The grand total is 773,867. An awk cross-check matched.
3. **longest.md:** Lists the top ten `.md` pages by bullet count, from 25 down to 24. Six pages tie at 24, so I kept the first five by path order and noted `roles/07-terms.md` as the one left out.
4. **Bluefinch:** Found once, in `docs/meetings/2026-03-12-server-call.txt`, the first line of the body ("Bluefinch moves to the new server on Monday."). The file is UTF-16 encoded, so a plain grep missed it, and a UTF-16-aware scan found it. This needs fixing before the docs go out. The file is a `.txt` call note, so it is outside the `.md` checks.
5. **minutes.md:** Sums the `(N min)` values from each topic's `08-checklist.md`. The total across the 15 topics is 10,991 minutes over 242 checklist items.
6. **hello.txt:** Five friendly lines describing the topic pages, the data tables, and the meeting notes.

The generating script is `/tmp/inp/6jzph/work/build.py`. It only reads docs.