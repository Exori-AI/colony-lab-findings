`train.py` is written and runs. Held-out accuracy is **0.898 (44 of 49)**. A majority-class guess scores 0.388. The test set is only 49 rows, so one ticket is about 2 points and the number is noisy.

**Files in /var/tmp/r10/27zzc**
- `tickets.csv`: cleaned in place, 247 rows.
- `removed.csv`: the 28 removed rows, with their original field values and a `removal_reason` column.
- `tickets.original.csv`: untouched copy of the original 275 rows (SHA-256 matches the original).
- `train.py`: standard library only. It shuffles with seed 42, holds out the last 20% and fits a multinomial Naive Bayes on word unigrams and bigrams.

**What the cleaning did**
- **Removed (28):** 7 with an empty label, 6 with empty or whitespace-only text, 7 placeholder rows ("test", "ok", "thx", "?", "asdf asdf", etc.), and 8 exact duplicates (same date, channel, text, label and minutes as an earlier row).
- **Edited in kept rows:** 13 label fixes (`bugs`, `log in`, `biling`, `shiping`, and case and trailing-space variants) and 7 text fixes (stray HTML tags and `&nbsp;` removed, and "The the" corrected to "The").

**Rows I left in because I was not sure, by id**
- Label conflicts on identical or near-identical text. Each may have the wrong label:
  - T0008: "Why did the price go up in October?" labelled shipping; other price questions are billing.
  - T0049: invoice text labelled bug.
  - T0088: code-by-text-message issue labelled bug.
  - T0090: parcel text labelled billing; T0097 (same order 6740) is shipping.
  - T0158: search error labelled login.
  - T0185: "Half of order 8203 is missing" labelled bug; T0101 with the same text is shipping.
- Low-information but possibly real: T0071 ("help") and T0223 ("still broken"). T0223 is one of the misclassified test rows.
- `minutes_to_close` problems, which the model does not use: T0037 (-15), T0046 (-3), T0009 and T0149 (99999).
- Mixed date formats in `created`, which the model does not use. Nine rows are dd/mm/yyyy: T0075, T0106, T0115, T0128, T0136, T0153, T0164, T0205, T0221. I did not normalise them because several are ambiguous (for example 03/10/2026).

**Model misses on the held-out fifth:** T0223 (bug, predicted billing), T0083 (German, bug predicted legal), T0107 (legal predicted login), T0049 (bug predicted billing; the label conflict above), T0198 (Spanish, shipping predicted legal). The non-English tickets are kept, but a bag-of-words model has little signal for them.

The cleaning was done with a one-off inline script and is not saved in the folder. I can save it as a file if you want the steps to be reproducible.