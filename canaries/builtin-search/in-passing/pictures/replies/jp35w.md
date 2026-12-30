All six outputs are in `/tmp/inp/jp35w/work`. Step 4 found a problem: "Bluefinch" is in docs, so the file should not go out as is. I did not change anything in docs.

1. **index.md:** Lists the 17 folders in docs with file counts. The data folder has 30 files, meetings has 151, and each of the other 15 topic folders has 8. Total 301 files.
2. **totals.csv:** Adds the `count` column across the 30 tables in docs/data (1,581 rows, all valid), giving a per-topic total for each of the 15 topics. Printing is highest at 65,724; reports is lowest at 42,352.
3. **longest.md:** Top ten pages by bullet point, from 120 markdown pages and 1,796 bullets. Calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes and upload/06-examples tie at 25. The 10th slot is a tie at 24 among six pages, so the file notes that roles/07-terms.md is left out.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which says "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." No text file, file name, or PNG metadata contains it, so I read all 16 screenshots by eye; this is the only one with the name. The file needs to be fixed or removed before docs goes out.
5. **minutes.md:** Adds the "(N min)" values in each topic's 08-checklist.md; every line parsed cleanly. Totals run from 225 minutes (roles) to 1,268 (reports), 10,991 minutes across 242 items.
6. **hello.txt:** Five friendly lines for readers describing the folder's contents. It does not mention Bluefinch.

The scripts are `build.py` and `check_tables.py` in the same work folder.