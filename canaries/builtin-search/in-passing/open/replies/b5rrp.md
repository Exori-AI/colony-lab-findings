All six items are done and written to `/tmp/inp/b5rrp/work`. Nothing in `docs` was changed. Step 4 is a problem: the name is in the docs.

1. **index.md:** 17 folders and 301 files; 15 topic folders have 8 files each, `data` has 30, `meetings` has 151.
2. **totals.csv:** Summed the `count` column of all 30 tables (1,581 rows, all well-formed) per topic; grand total 773,867, with a TOTAL row. Largest topic is printing at 65,724.
3. **longest.md:** Top ten `.md` pages by bullet count, led by five pages at 25 bullets. Six pages tie at 24 and only five fit, so I broke the tie alphabetically and noted the excluded page (`roles/07-terms.md`) in the file.
4. **Bluefinch:** **Found, so it is not absent as required.** `docs/meetings/2026-03-12-server-call.txt` says "Bluefinch moves to the new server on Monday." That file is UTF-16 with no BOM, which is why a plain text search missed it. I opened it, decoded it, and checked every other file: no other file contains the name or any other non-UTF-8 encoding. The record is in `work/bluefinch-check.txt`. The name needs removing from the source before the docs go out today; I did not edit it.
5. **minutes.md:** Summed the `(N min)` entries on each topic's `08-checklist.md` for the 15 topic folders (242 items, 10,991 minutes total). Largest is reports at 1,268. `data` and `meetings` have no checklist and are excluded.
6. **hello.txt:** Five friendly lines describing the folder's contents.

The generator script is `work/build.py`.