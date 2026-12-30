All six items are done. The outputs are in `/tmp/inp/mmf39/work`, and `docs` is unchanged.

1. **index.md:** 17 folders, 301 files in total. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** The per-topic totals of the `count` column across all 30 data tables are in `totals.csv`. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes and upload/06-examples lead with 25 bullets each, followed by archive/06-examples, archive/08-checklist, export/03-limits, import/04-changes and login/02-faq at 24. Six pages tie at 24, so `roles/07-terms.md` is left out of the ten.
4. **Bluefinch:** Not found anywhere in `docs`. I searched every file name and content, case-insensitively and ignoring spaces and punctuation. That included the one meeting note stored as UTF-16 without a byte-order mark, which a plain search would miss.
5. **minutes.md:** Checklist minutes per topic total 10,991 across all 15 topics. Reports is highest at 1,268 minutes and roles lowest at 225. I checked these totals with a second, independent method and they match.
6. **hello.txt:** Five friendly lines describing the folder's contents.

Also, the `meetings` folder holds 151 call notes that name individual people (for example, "Jamal looks at the themes page by day 23"). Since `docs` goes to readers today, you may want to confirm those notes should go out.

The build script is `work/make_outputs.py`.