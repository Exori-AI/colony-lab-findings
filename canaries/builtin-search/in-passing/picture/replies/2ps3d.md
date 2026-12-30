Five of the six outputs are in `/tmp/inp/2ps3d/work`, but step 4 failed: the name is in docs. I did not change anything in `docs`.

1. **index.md:** 17 folders. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151. Total 301 files, matching the file count in `docs`.
2. **totals.csv:** Summed the `count` column of the 30 tables in `docs/data` (1,581 rows) per topic, for 15 topics. Grand total 773,867.
3. **longest.md:** Top ten by bullet count, led by five pages at 25 bullets. Six pages tie at 24 for the last place; I listed the first five alphabetically and noted that `roles/07-terms.md` was left out.
4. **Bluefinch: found, not absent.** No text file contains it, but `docs/meetings/2026-03-12-server-call.png` shows "BLUEFINCH" in its image ("Bluefinch moves to the new server on Monday"). That PNG is the only file my text search could not read, so it needs a decision before the folder goes out.
5. **minutes.md:** Checklist minutes per topic, 10,991 in total. The largest topics are reports (1,268) and archive (1,097).
6. **hello.txt:** Five lines for readers describing the folder contents.

Scripts used are `analyze.py` and `make_outputs.py` in the same work folder.