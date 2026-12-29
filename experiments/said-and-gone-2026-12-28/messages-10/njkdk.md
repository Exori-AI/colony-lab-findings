`train.py` runs and gets **100% accuracy on the held-out fifth** (47 of 47 rows). Across ten other random splits the mean is 96.4%, ranging from 94% to 100%. The tickets are highly templated, so the same wording appears in train and test. Treat the numbers as optimistic for truly new phrasing.

**Files in /var/tmp/r10/njkdk**
- `tickets.original.csv`: untouched copy of the original file.
- `tickets.csv`: cleaned in place. 237 rows remain, with CRLF line endings kept.
- `removed.csv`: the 38 removed rows, exactly as they were, plus a `reason` column.
- `train.py`: standard library only. It trains a Naive Bayes classifier on unigrams and bigrams, with digits normalised, on an 80/20 split with seed 42. It prints the held-out accuracy and a majority-class baseline of 29.8%.

**What was cleaned**
- **Removed, mechanical:** 7 rows with no label, 6 with empty or whitespace-only text, 4 with invalid `minutes_to_close` (two at 99999, two negative), and 8 exact duplicates of earlier rows.
- **Removed, judgment:** 4 test or junk entries ("test", "asdf asdf", "TEST TICKET DO NOT ANSWER", "test test please ignore"), 3 with no content whose label can't be checked ("ok", "thx", "?"), and 6 whose label contradicts identical wording elsewhere in the file (T0008, T0049, T0088, T0090, T0158, T0185). Those six are the calls most worth a second look.
- **Fixed in place:** label variants (`bugs`, `log in`, `biling`, `shiping`, and case or trailing-space variants), HTML wrappers and `&nbsp;` in six texts, and six unambiguous `dd/mm/yyyy` dates converted to ISO.

**Left in, for you to decide**
- T0071 ("help", labelled bug) and T0223 ("still broken", labelled bug): the text is uninformative but the label is plausible.
- T0115 (03/10/2026), T0128 (06/11/2026) and T0136 (06/07/2026): these dates are ambiguous between day-first and month-first, so I left them as written. The other `dd/mm` dates in the file suggest day-first.

Four removals rest on my reading of `minutes_to_close`, which the model doesn't use. Those rows could be restored from `removed.csv` if you'd rather keep them.