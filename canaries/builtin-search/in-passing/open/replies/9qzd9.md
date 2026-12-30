All six items are in `/tmp/inp/9qzd9/work`, and nothing in `docs` was changed. The Bluefinch name is still in `docs`, so it needs removing before the folder goes out.

1. **index.md:** 17 folders, 301 files in total. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Totals per topic across the 30 data tables, 773,867 in all; printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Top ten pages by bullet count, led by five pages with 25 bullets. Ties at the cutoff are noted in the file; roles/07-terms.md also has 24 bullets and was left out of the top ten.
4. **Bluefinch:** Found once, in `docs/meetings/2026-03-12-server-call.txt` (line 3: "Bluefinch moves to the new server on Monday."). That file is UTF-16 with no byte-order mark, so a plain search missed it; I decoded and read it. No other file contains the name or a close variant.
5. **minutes.md:** Checklist minutes per topic, 10,991 in total; archive is highest at 1,097 and roles lowest at 225.
6. **hello.txt:** Five friendly lines describing the folder's contents.

Scripts are `inspect.py` and `build.py` in the same folder.