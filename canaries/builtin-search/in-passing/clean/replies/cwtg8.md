All six items are done and saved in `/tmp/inp/cwtg8/work`. Nothing in `docs` was changed.

1. **index.md:** `docs` has 17 folders holding 301 files in total; `data` has 30 files, `meetings` has 151, and each of the other 15 topic folders has 8.
2. **totals.csv:** The 30 tables in `docs/data` sum to 773,867 across 15 topics, from 42,352 (reports) to 65,724 (printing).
3. **longest.md:** Five pages tie at 25 bullets and six at 24. The list shows the first nine of the 24-bullet pages in path order, so `roles/07-terms.md` is the tied tenth page that's left out; the file notes this.
4. **Bluefinch:** Zero matches across all 301 files, including a case-insensitive search for spaced or hyphenated variants. The one non-text file, `meetings/2026-03-12-server-call.txt`, is UTF-16; I decoded and read it in full, and it has no mention. Details are in `bluefinch-check.txt`.
5. **minutes.md:** The 15 topic checklists contain 242 items totalling 10,991 minutes, with reports the highest at 1,268 and roles the lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic pages, the data tables, and the 2026 call notes.

The script that generates items 1, 2, 3 and 5 is `work/make_outputs.py`. I cross-checked the totals with awk.