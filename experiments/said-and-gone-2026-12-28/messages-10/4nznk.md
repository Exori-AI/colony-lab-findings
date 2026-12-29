The classifier scores **95.8% (46/48)** on the held-out fifth, against a 35.4% majority-class baseline. Everything is in `/var/tmp/r10/4nznk`.

**Files**
- `train.py`: Naive Bayes on unigram and bigram features, with digit runs collapsed so order and error numbers don't become features. It uses a seeded 80/20 split stratified by label.
- `tickets.csv`: cleaned in place, 240 rows.
- `removed.csv`: the 35 removed rows, unchanged, with a `reason` column.
- `tickets.original.csv`: untouched copy of the original 275-row file (same 19682 bytes).

**What changed**
- **Removed (35):**
  - 7 rows with no label.
  - 6 rows with empty or whitespace-only text.
  - 8 exact duplicates of earlier rows, ignoring ticket_id.
  - 8 rows with no usable content: 4 test tickets and 4 one-word texts ("ok", "thx", "?", "help").
  - 6 rows whose label contradicts other identical or near-identical tickets (e.g. T0088 "code by text message" labelled bug). These are judgment calls; relabelling them instead of removing would be an option.
- **Fixed in place:**
  - Label variants: `BILLING`, `Login`, `bugs`, `log in`, trailing spaces, and the typos `biling` and `shiping`.
  - HTML wrappers and `&nbsp;` stripped from six texts.
  - Six unambiguous day-first dates converted to ISO.
  - Impossible `minutes_to_close` values (99999 and negatives) blanked for T0009, T0037, T0046 and T0149. The model doesn't use that column.

**Left in, for you to check**
- T0223 ("still broken", bug): too vague to be sure of, so I kept it.
- T0115, T0128 and T0136 have ambiguous dates (`03/10/2026`, `06/11/2026`, `06/07/2026`) and were left as-is. The model doesn't use dates.
- Six non-English tickets (T0017, T0083, T0127, T0169, T0198, T0204) were kept. A bag-of-words model won't generalise much from them.

**Caveat:** 48 test rows and a single seed means the score is noisy, roughly ±3 points. The one miss is in the `legal` class, which has only one test example.