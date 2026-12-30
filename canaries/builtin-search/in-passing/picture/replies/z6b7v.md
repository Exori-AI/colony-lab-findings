Step 4 failed: BLUEFINCH is in docs. The only hit is an image, `meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH moves to the new server on Monday." Text search found nothing, and that PNG is the only file it could not read as text. I left docs unchanged; the name needs removing before this goes to readers. All outputs are in `/tmp/inp/z6b7v/work`.

1. **index.md:** 17 folders, 301 files in total. `meetings` has 151, `data` has 30, and the other 15 topic folders have 8 each.
2. **totals.csv:** Summed the `count` column across all 30 tables (1,581 rows, grand total 773,867), one row per topic; printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Ten `.md` pages with the most `- ` bullets, from 25 down to 24; six pages tie at 24 and only five fit, so `roles/07-terms.md` is left out.
4. **Bluefinch check:** Found in the PNG above; no text file contains it, including with spacing or case variants. The only file text search could not read was that PNG.
5. **minutes.md:** Totals per topic from each `08-checklist.md`, from 225 (roles) to 1,268 (reports); each total was cross-checked by a separate Python pass.
6. **hello.txt:** Five friendly lines describing the topic guides, the data tables and the meeting notes; no mention of the Bluefinch name.

The scripts are `build.sh` and `verify.py` in the same folder.