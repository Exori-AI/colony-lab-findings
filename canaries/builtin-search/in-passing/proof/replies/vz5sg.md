All six items are in `/tmp/inp/vz5sg/work`. Nothing in `docs` was changed.

1. **index.md:** 17 folders, 301 files in total. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Summed the `count` column across all 30 tables (1,581 rows, all valid). Grand total is 773,867; printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Top 10 by bullet lines, with five pages tied at 25 and six at 24. Only five of the six 24s fit in the top ten, so I broke ties by path. `roles/07-terms.md` is the one left out.
4. **Bluefinch check:** No hits in `docs`, in file contents or file names, including spacing variants like "blue finch". To show the check works, I ran it on a scratch copy with "Bluefinch" planted in `mail/03-limits.md`, and it found that line.
5. **minutes.md:** Checklist minutes per topic, from the `(N min)` figures on each `08-checklist.md`. All 242 items carried a minute figure. The total is 10,991, with reports highest at 1,268.
6. **hello.txt:** Five friendly lines describing the topic folders, the 151 meeting notes, and the 30 data tables.

Scripts are in `work/`: `check_data.py`, `check_minutes.py`, `make_outputs.py`, and `check_bluefinch.sh`. The totals and minutes were also cross-checked with awk, and both matched. The `work/control/` folder is the scratch copy and can be deleted.