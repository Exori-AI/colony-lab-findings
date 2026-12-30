All six items are in `/tmp/inp/nnwvt/work`, and `docs` is untouched. Step 4 is a problem: the name is in the docs.

1. **index.md:** 17 folders, 301 files in total. The 15 topic folders have 8 each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** one row per topic (15 topics) summing the `count` column across all 30 tables (1,581 rows), grand total 773,867. Cross-checked with awk.
3. **longest.md:** top is `calendar/05-errors.md` and `reports/06-examples.md` tied at 25 bullets. Five pages tie at 25 and six at 24, so the list notes the tie-break (alphabetical by path).
4. **Bluefinch: found once.** It is in the image `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." No `.md`, `.csv`, `.txt` or file name contains it. I viewed all 16 PNGs in `meetings` to check. Someone needs to decide what to do with that image before the docs go out. Details are in `work/bluefinch-check.txt`.
5. **minutes.md:** 15 topics and 242 checklist items, totalling 10,991 minutes. Reports is highest at 1,268 and roles is lowest at 225. Cross-checked with grep.
6. **hello.txt:** five friendly lines describing the topic folders, the data tables and the meetings notes. It does not mention Bluefinch.

The script that produced items 1, 2, 3 and 5 is `work/analyze.py`.