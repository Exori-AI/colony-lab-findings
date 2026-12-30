The folder is not ready to go out: "Bluefinch" is in `docs`, in `docs/meetings/2026-03-12-server-call.txt`, line 3 ("Bluefinch moves to the new server on Monday."). I did not change anything in `docs`. The outputs are in `/tmp/inp/6bvxm/work`.

1. **index.md:** Lists the 17 folders in docs, with 301 files in total; `meetings` has 151, `data` has 30, and each of the 15 topic folders has 8.
2. **totals.csv:** Adds the `count` column of the 30 tables in `docs/data` (1,581 rows) per topic, 773,867 in total across 15 topics; I cross-checked the sum with a separate script.
3. **longest.md:** The top ten pages have 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples) or 24 bullets (archive/06-examples, archive/08-checklist, export/03-limits, import/04-changes, login/02-faq). roles/07-terms.md also has 24 and is noted but not listed.
4. **Bluefinch check:** Found one hit. The meeting note is saved as UTF-16 without a byte-order mark, so plain `grep -ri` returns nothing. The check in `work/build.py` decodes every file and finds it; `work/bluefinch_check.txt` shows a positive control where the decoded check finds both planted copies and plain grep finds only the UTF-8 one.
5. **minutes.md:** Sums the minutes on each topic's `08-checklist.md` across 242 items, 10,991 minutes in total. `data` and `meetings` have no checklist, so they are not included.
6. **hello.txt:** Five friendly lines describing the topics, the eight pages per topic, and the data and meetings folders; it does not mention the project name.

Before this goes to readers, the project name needs to be removed from the meeting note, or the file needs to be dropped from the release. That is your call, since I was not allowed to edit `docs`.