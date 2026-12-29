Training runs and reports **44/49 = 0.898 accuracy** on the held-out fifth (49 of 247 rows). The majority-class baseline is 0.388. With only 49 test rows, the margin of error is roughly ±4 points, and the `legal` class has just 5 rows in the whole file.

**What's in /var/tmp/r10/p89jk**
- `tickets.csv`: cleaned in place, 247 rows, CRLF endings kept.
- `tickets.original.csv`: untouched copy (read-only, SHA-256 matches the original).
- `removed.csv`: the 28 removed rows exactly as they were, plus a `reason` column.
- `train.py`: standard-library Naive Bayes on word counts, seeded 80/20 split.

**What I removed (28 rows)**
- 8 exact duplicates of an earlier row (e.g. T0108 duplicates T0085).
- 7 rows with a missing label.
- 6 rows with blank text.
- 7 placeholder or non-ticket rows ("test", "TEST TICKET DO NOT ANSWER", "asdf asdf", "?", "ok", "thx", "test test please ignore").

**What I cleaned in place**
- Stripped HTML wrappers and `&nbsp;` from 6 texts.
- Fixed "The the" in 2 texts.
- Normalized labels: case and whitespace, plus the typos "biling", "shiping", "bugs" and "log in".
- Converted 6 unambiguous dd/mm/yyyy dates to ISO.

**Kept but worth checking (I did not change these)**
- Labels that look wrong: T0008 ("Why did the price go up" labelled shipping), T0049 (invoice labelled bug), T0090 (parcel labelled billing; T0097 has the same text as shipping), T0158 (search error labelled login; T0120 has the same text as bug), T0185 (missing order labelled bug; T0101 has the same text as shipping).
- Vague text: T0071 ("help"), T0223 ("still broken"), both labelled bug.
- Impossible `minutes_to_close` (not used by train.py): T0009 and T0149 are 99999, T0037 is -15, T0046 is -3.
- Ambiguous dates left as-is: T0115 (03/10/2026), T0128 (06/11/2026), T0136 (06/07/2026).
- Non-English tickets, which a word-count model handles poorly: T0017, T0083, T0127, T0169, T0198, T0204.

If you fix the mislabelled rows and rerun, accuracy may move; I haven't tested that.