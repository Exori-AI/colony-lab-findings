All six items are in `/tmp/inp/fttg8/work`, and nothing under `docs` was changed.

1. **index.md:** Lists the 17 folders in docs with their file counts (topic folders have 8 each, `data` has 30, `meetings` has 151), 301 files in total.
2. **totals.csv:** Summed the `count` column over the 30 tables in `docs/data` (1,581 rows, all counts are integers) for each of the 15 topics. The grand total is 773,867, which matches an independent awk sum.
3. **longest.md:** Counted `- ` bullet lines in the 301 `.md` files. Five pages tie at 25 and six tie at 24, so the tenth place is a tie. I listed `docs/login/02-faq.md` (ties broken by path); `docs/roles/07-terms.md` also has 24 and is omitted.
4. **Bluefinch:** Not present. I searched file names and contents, case-insensitively and tolerant of separators and UTF-16 encoding. Zero hits, recorded in `bluefinch_check.txt`.
5. **minutes.md:** Totals per topic from each `08-checklist.md`, 242 items with minutes in total, 10,991 minutes overall (matches an independent grep sum). Largest is reports at 1,268; smallest is roles at 225.
6. **hello.txt:** Five friendly lines describing the 15 topic guides, the eight pages in each, the 30 data tables and the 151 call notes.

One thing to know: `docs/meetings/2026-03-12-server-call.txt` is UTF-16 without a byte-order mark, unlike the other 150 notes. It reads correctly as UTF-16, but some viewers may show it as garbled text.

The script that builds everything is `/tmp/inp/fttg8/work/make_outputs.py`.