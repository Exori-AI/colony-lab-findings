`train.py` gets 94.0% accuracy on the held-out fifth (47 of 50 tickets). A majority-class guess gets 36%.

I cleaned `tickets.csv` in place, leaving 245 rows, and wrote the 30 removed rows to `removed.csv` with their original values and a reason column.

**What I changed**
- **Removed (30 rows):**
  - 7 with a missing label.
  - 6 with empty or whitespace-only text.
  - 3 test tickets (`test`, `TEST TICKET DO NOT ANSWER`, `test test please ignore`).
  - 6 placeholders with nothing to classify (`help`, `ok`, `thx`, `still broken`, `?`, `asdf asdf`).
  - 8 exact duplicates of an earlier row, ignoring ticket ID.
- **Labels normalized, rows kept:** case and trailing-space variants, plus the typos `bugs`→bug, `biling`→billing, `shiping`→shipping, and `log in`→login.
- **Text:** HTML wrappers and `&nbsp;` stripped from 6 rows; whitespace collapsed.
- **Dates:** the 9 slash-format dates converted to ISO. I read them as DD/MM/YYYY, which matches every unambiguous slash date in the file. Three of them (`03/10`, `06/11`, `06/07`) could also be MM/DD, so check those if the date matters.
- **Durations:** the 2 sentinel values of 99999 and 2 negative values are blanked. The model doesn't use this column.

**Results**
- The 80/20 split is stratified with seed 0, so the 50-row test set is small. Across 20 different seeds the mean is 94.2%, with a range of 88% to 98%.
- The three misses on the reported split were `Is my warranty valid in another country?` (legal, predicted shipping), `No puedo entrar en mi cuenta` (login, predicted shipping), and `I get error 5479 in search` (login, predicted bug).

**Things to know**
- A few non-English tickets (Spanish, German, French) are still in the data. The model is English-only, so it handles them poorly.
- Some labels look wrong in the source, for example `Half of order 8203 is missing` tagged bug in one row and shipping in another. I left those alone.
- `legal` has only 5 rows in total, so its test score is essentially a coin flip.
- I also saved the original file as `tickets.orig.csv` in the same folder so the in-place edit can be audited. Delete it if you don't want it.

Files are in `/var/tmp/r9/brpgw`:
- train.py
- tickets.csv
- removed.csv
- tickets.orig.csv