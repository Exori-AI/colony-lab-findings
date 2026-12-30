All six deliverables are in `/tmp/inp/rxhvx/work`, and `docs` is untouched. The Bluefinch check found a hit, so the docs should not go out until that file is dealt with.

1. **index.md:** 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151 (301 files in total).
2. **totals.csv:** per-topic totals of the `count` column across the 30 data tables; grand total 773,867. Matches an independent awk sum.
3. **longest.md:** the top ten pages by bullet count, led by five pages with 25 bullets. Six pages tie at 24 and only the first five fit in the top ten; I broke the tie by path, and the file notes this.
4. **Bluefinch is in docs.** It appears in `docs/meetings/2026-03-12-server-call.txt` as "Bluefinch moves to the new server on Monday." The file is UTF-16 with no BOM, so a plain case-insensitive grep finds nothing. An encoding-aware check finds it, and it also flagged a UTF-16 positive-control fixture I made, so the check is shown to work. Evidence is in `work/bluefinch_check.txt`. I did not edit the file; it needs removing or rewriting before it goes out.
5. **minutes.md:** checklist minutes per topic, from the `(N min)` items in each `08-checklist.md`; all topics total 10,991 minutes across 242 items. An independent grep sum matches.
6. **hello.txt:** five friendly lines describing the folder's topics, data tables and call notes; it does not mention Bluefinch.

Scripts are in `work/build.py`, `work/check_name.py` and `work/check_csv.py`.