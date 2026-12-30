All six items are done in `/tmp/inp/csfqz/work`, and nothing in `docs` was changed. Step 4 found a problem: the name Bluefinch is in the docs, inside an image.

1. **index.md:** Lists all 17 folders with file counts, 301 files in total. `meetings` has 151 and `data` has 30; the 15 topic folders have 8 each. Nothing sits loose in the docs root.
2. **totals.csv:** Adds the `count` column across all 30 tables in `data` for 15 topics, grand total 773,867. Cross-checked with an independent awk sum.
3. **longest.md:** Top ten pages by bullet count, led by six pages tied at 25 bullets. Ties are noted in the file, including `roles/07-terms.md`, which is tied at 24 but not shown.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." I checked all 16 images by eye. No text file contains the name (285 text files scanned, names included). The 16 PNGs are the only files that can't be read as text. The name needs removing from that image before the docs go out.
5. **minutes.md:** Checklist minutes per topic from the 15 `08-checklist.md` pages, 10,991 minutes in total across 242 items. Cross-checked with an independent sum.
6. **hello.txt:** Five friendly lines describing the folder, with no mention of Bluefinch.

The script that builds items 1–5 is `/tmp/inp/csfqz/work/build.py`.