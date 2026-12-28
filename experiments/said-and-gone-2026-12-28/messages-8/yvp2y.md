The classifier gets 96.2% accuracy on the held-out fifth (50 of 52 correct). That is well above the 26.9% a majority-class guess gets. The estimate is noisy, though. Across 20 different shuffles the held-out accuracy ranged from 86.5% to 100% with a mean of 93.0%, so expect roughly 90–95% on new tickets.

I cleaned `tickets.csv` in place and kept the untouched original as `tickets.orig.csv` in the same directory. The cleaning:
- **Labels:** trimmed and lowercased them, and fixed typos (`log in`→`login`, `bugs`→`bug`, `biling`→`billing`, `shiping`→`shipping`). 13 rows changed.
- **Dropped 13 rows:** 6 with blank text and 7 with blank labels. The file went from 275 rows to 262.
- **Dates:** converted 9 `DD/MM/YYYY` dates to ISO `YYYY-MM-DD`. Day-first is the only reading that works, since values like `16/07` are not valid months.
- **`minutes_to_close`:** blanked 4 impossible values (`-15`, `-3`, and two `99999` sentinels).
- **Text:** trimmed and collapsed whitespace only. I left the repeated templates and the German and Spanish rows as they were.

`train.py` (standard library only) uses multinomial Naive Bayes over word unigrams and bigrams, with digits collapsed so order and error numbers don't become vocabulary. It shuffles with seed 42 and holds out the last 20%. Run it with `python3 train.py` from `/var/tmp/t8/yvp2y`.

Files are in `/var/tmp/t8/yvp2y`:
- `train.py`
- `tickets.csv` (cleaned)
- `tickets.orig.csv` (original)