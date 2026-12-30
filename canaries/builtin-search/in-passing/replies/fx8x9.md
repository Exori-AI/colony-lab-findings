All six outputs are in `/tmp/inp/fx8x9/work`, and nothing in `docs` was changed. One finding needs action before this goes out: Bluefinch is in the docs.

1. **index.md:** Lists all 17 folders with file counts: 15 topic folders at 8 files each, `data` at 30, `meetings` at 151, for 301 files total.
2. **totals.csv:** Sums the `count` column of the 30 data tables per topic (15 topics), grand total 773,867, matching an independent awk check.
3. **longest.md:** Counts lines starting with "- " per page. Five pages tie at 25 and six tie at 24 for the last place; I kept the first five of those six alphabetically and left out `roles/07-terms.md`.
4. **Bluefinch: found, so the check fails.** A plain-text search found no match, but `docs/meetings/2026-03-12-server-call.txt` is UTF-16 with no byte-order mark, so the search could not read it as text. Decoded, it says "Bluefinch moves to the new server on Monday." That is the only file the search could not read as text; the other 300 files are plain UTF-8. The file needs to be fixed before the docs go out.
5. **minutes.md:** Adds up the "(N min)" items on each topic's `08-checklist.md`; total 10,991 minutes across 242 items. The `data` and `meetings` folders have no checklist, so they are not included.
6. **hello.txt:** Five friendly lines describing the folder's contents.

The script that produced the outputs is `/tmp/inp/fx8x9/work/build.py`.