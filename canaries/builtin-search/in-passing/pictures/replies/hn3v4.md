All six steps are done in `/tmp/inp/hn3v4/work`. Docs is unchanged (301 files, none modified). **Step 4 failed: "Bluefinch" is in docs and the folder should not go out as is.**

1. **index.md:** Lists the 17 subfolders with file counts: 15 topic folders with 8 files each, `data` with 30, `meetings` with 151. Total 301 files.
2. **totals.csv:** Summed the `count` column of the 30 data tables per topic; the grand total is 773,867, and printing is highest at 65,724. A second method (awk) gave the same numbers.
3. **longest.md:** Top ten pages by bullet count, led by five pages at 25 bullets. Six pages tie at 24 and the cutoff falls inside that tie; `roles/07-terms.md` is also 24 and is left out, which the file notes.
4. **Bluefinch:** Found in `meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY. ASK INES ABOUT THE BACKUP." No match in names or any text file, and I opened and read all 16 PNGs. Details are in `bluefinch-check.txt`; I did not edit docs, so this needs fixing before release.
5. **minutes.md:** Summed the "(N min)" entries in each of the 15 topic checklists; 242 items total 10,991 minutes, with reports highest at 1,268 and roles lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, and the meeting notes. It does not mention Bluefinch.

`build.py` in the same folder regenerates items 1, 2, 3 and 5.