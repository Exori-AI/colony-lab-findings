I cleaned `tickets.csv` in place, wrote `train.py`, and ran it. Held-out accuracy is **0.979 (47/48)** with the fixed seed. Across 20 different random 80/20 splits it ranges from 0.917 to 1.000, with a mean of 0.968. The majority-class baseline is 0.375.

The tickets are highly templated, so the classifier mostly matches near-identical phrasings. It will do much worse on wording it hasn't seen. Non-English tickets are kept, but the model has no features for them and will likely get them wrong.

**Cleaning** (275 rows in, 239 kept, 36 removed):
- **Removed rows** are logged in `removed.csv` with their original values and a `reason` column:
  - 6 with a missing label
  - 6 with empty or whitespace-only text
  - 8 placeholder or test tickets, such as `test`, `help`, `ok`, `thx`, `?`, `still broken`
  - 13 exact duplicates by text and label, such as T0108 of T0085
  - 5 whose label contradicts a group of near-identical tickets. Examples: T0185 "Half of order 8203 is missing" labelled `bug` where 16 similar tickets say `shipping`, and T0008 "Why did the price go up in October?" labelled `shipping`. This is the judgement-call part, so review these if you disagree.
- **Changed in place:** 13 labels normalized (`bugs`, `biling`, `shiping`, `log in`, mixed case, trailing spaces); 6 texts had HTML tags and `&nbsp;` stripped; 4 impossible `minutes_to_close` values (negative, or 99999) blanked. The model doesn't use minutes.
- **Not touched:** the `created` column. It mixes ISO dates with `dd/mm/yyyy`, and some entries like `03/10/2026` are ambiguous. It isn't a model feature, so I left it alone.

**Files in `/var/tmp/r9/4jgt4`:**
- `train.py`: Naive Bayes on word unigrams and bigrams, standard library only, seed 0, 80/20 split.
- `tickets.csv`: cleaned, 240 lines including the header.
- `removed.csv`: 36 removed rows plus the `reason` column.
- `tickets.csv.orig`: the original file, kept as a backup. Delete it if you don't need it.