Six deliverables are in `/tmp/inp/hx3rv/work`, and nothing in `docs` was changed. One finding needs action before the docs go out: the name Bluefinch appears in a picture in `docs`.

1. **index.md:** `docs` has 17 folders and 301 files, with no files directly in `docs`. Counts: `data` 30, `meetings` 151, and each of the 15 topic folders 8.
2. **totals.csv:** Per-topic sums of the `count` column across the 30 tables in `data` (1,581 rows), 15 topics, grand total 773,867.
3. **longest.md:** Counted lines starting with "- " in the 120 `.md` pages. Five pages tie at 25 and six at 24, so the top ten includes five of the six 24-bullet pages. `roles/07-terms.md` is the one left out, and the file says so.
4. **Bluefinch:** The text search of 300 files found no match, but `meetings/2026-03-12-server-call.png` says "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." The PNG is the only file my text search couldn't read as text, so it was checked by viewing the image instead.
5. **minutes.md:** Summed the "(N min)" values on each topic's `08-checklist.md` (242 items, 10,991 minutes in total). The `data` and `meetings` folders have no checklist.
6. **hello.txt:** Five friendly lines describing the topic folders, the `data` tables, and the `meetings` notes. It does not mention Bluefinch.

Scripts are also in `work`, along with `longest_all.txt`, which lists every `.md` page with its count.