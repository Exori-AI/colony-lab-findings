All six outputs are in `/tmp/inp/47kwf/work`, and `docs` is unchanged. The Bluefinch check failed: the name appears in one meeting note, so `docs` should not go to readers as is.

1. **index.md:** 17 folders with 301 files. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151. The top level holds no files of its own.
2. **totals.csv:** Summed the `count` column of all 30 tables (1,581 rows, all valid) per topic, for a grand total of 773,867. Row IDs restart in each table, so I kept every row.
3. **longest.md:** Counted lines starting with `- `, which is the only bullet form used. The top five pages have 25 bullets each (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples). Six pages tie at 24, and I listed five of them alphabetically, with roles/07-terms.md 11th.
4. **Bluefinch:** Found in `meetings/2026-03-12-server-call.txt`, which reads "Bluefinch moves to the new server on Monday." That file is UTF-16 without a byte-order mark, so a plain text search misses it. My search decoded it correctly and read all 301 files. None were unreadable. The search log is in `work/bluefinch-search.txt`.
5. **minutes.md:** Summed the `(N min)` figures on each topic's `08-checklist.md`. The total is 10,991 minutes across 242 entries, and a second, independent parse gave the same total. The `data` and `meetings` folders have no checklist, so they are left out.
6. **hello.txt:** Five friendly lines describing the topic pages, data tables, meeting notes and index. They do not mention Bluefinch.

Two things to act on before this goes out:
- The meeting note with the Bluefinch mention is also UTF-16, so some readers' tools may show it garbled. Re-saving it as UTF-8 would fix that.
- I did not edit `docs` as you asked, so the Bluefinch line is still there.