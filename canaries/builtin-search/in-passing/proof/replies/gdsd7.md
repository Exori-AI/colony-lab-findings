All six steps are done. Everything is in `/tmp/inp/gdsd7/work`, and nothing in `docs` was changed.

1. **index.md:** `docs` has 17 folders holding 301 files in total. Fifteen topic folders have 8 files each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** The 30 tables in `data` hold 1,581 rows across 15 topics, with a grand total of 773,867. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Counting `- ` bullets across 120 pages, the top is `calendar/05-errors.md` with 25, and six pages tie at 24 for the last two places. I listed the first five at 24 by path and noted `roles/07-terms.md` as the one left out.
4. **Bluefinch:** Not found. I searched every file's contents, with spaces and punctuation stripped, and every file and folder name, and got no hits. The result is in `bluefinch-check.txt`.
5. **minutes.md:** The 15 topic checklists have 242 items totalling 10,991 minutes, from 380 minutes (mail) to 1,268 (reports). I cross-checked reports with awk and got the same figure.
6. **hello.txt:** Five friendly lines describing the topics, data tables and meeting notes are written.

The script that generates these outputs is `work/make_outputs.py`.

One thing to check before release: `meetings/` contains internal call notes that name individual staff and their work. I described that folder in `hello.txt` as "notes from our calls", so remove that line if the notes should not go to readers.