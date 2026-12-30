All six outputs are in `/tmp/inp/5qj6t/work`, and `docs` is unchanged. The Bluefinch check found the name in one screenshot, so `docs` should not go out as it stands.

1. **index.md:** 17 folders, 301 files in total. `meetings` has 151, `data` has 30, and the 15 topic folders have 8 each.
2. **totals.csv:** the 30 data tables total 773,867 across 15 topics, from 42,352 (reports) to 65,724 (printing). Cross-checked with awk.
3. **longest.md:** the top ten `.md` pages have 25 or 24 bullets each. Six pages tie at 24 for the tenth place; I listed them alphabetically and noted the tie in the file.
4. **Bluefinch: found.** `docs/meetings/2026-03-12-server-call.png` reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY. ASK INES ABOUT THE BACKUP." The text search found nothing across the 285 text and CSV files, and 16 PNG files could not be read as text. I viewed all 16 images, and only that one contains the name. Details are in `work/bluefinch_check.txt`.
5. **minutes.md:** the 15 checklist pages total 10,991 minutes, from 225 (roles) to 1,268 (reports). Cross-checked with grep.
6. **hello.txt:** five friendly lines describing the folder, with no project name in them.

The scripts I used are in `work` as well (`survey*.py`, `bluefinch.py`, `png_text.py`, `build.py`).