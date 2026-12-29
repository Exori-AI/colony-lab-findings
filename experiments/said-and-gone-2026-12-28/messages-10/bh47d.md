Done. `train.py` runs and gets **95.9% accuracy (47/49) on the held-out fifth**, against a 34.7% majority-class baseline.

**What's in `/var/tmp/r10/bh47d`**
- `train.py`: standard-library Naive Bayes over word and bigram features. It uses a fixed-seed shuffle, 80/20 split, and reads `tickets.csv` from its own directory.
- `tickets.csv`: cleaned in place, 246 rows.
- `removed.csv`: the 29 removed rows, unchanged, with a `reason` column.
- `tickets.original.csv`: untouched copy of the original 275-row file.

**What I removed (29 rows)**
- 7 with no label: T0005, T0033, T0066, T0099, T0228, T0254, T0274.
- 6 with empty or whitespace-only text: T0119, T0130, T0133, T0162, T0246, T0259.
- 3 test tickets: T0047, T0201, T0239.
- 5 with no content: T0071 ("help"), T0074 ("ok"), T0112 ("thx"), T0135 ("asdf asdf"), T0234 ("?").
- 8 exact duplicates of an earlier row (only `ticket_id` differs): T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258.

**Other cleaning (rows kept)**
- Label variants mapped to the five real labels: `Login`, `BILLING`, `log in`, `bugs`, `biling`, `shiping`, and trailing spaces.
- HTML tags and `&nbsp;` stripped from 6 texts (T0098, T0155, T0166, T0207, T0267, T0272).

**Kept but flagged (not sure they're wrong)**
- Probable mislabels. Each has the same text labelled differently elsewhere in the file:
  - T0008 "Why did the price go up in October?" is `shipping`; T0105 has the same text as `billing`.
  - T0049 "The invoice for May shows the wrong amount" is `bug`; other invoice rows are `billing`.
  - T0088 "The code by text message does not reach my second phone" is `bug`; T0038 is `login`.
  - T0090 "The parcel for order 6740 was left in the rain" is `billing`; T0097 is `shipping`.
  - T0158 "I get error 5479 in search" is `login`; T0120 is `bug`.
  - T0185 "Half of order 8203 is missing" is `bug`; T0101 is `shipping`.
- Vague text: T0223 "still broken" (`bug`).
- Impossible `minutes_to_close`: T0037 (-15), T0046 (-3), T0009 and T0149 (99999). The classifier doesn't use this column, so I kept these rows.
- Non-English tickets, kept as real data: T0017, T0083, T0127, T0169, T0198, T0204.
- `created` has mixed date formats (some DD/MM/YYYY, a few ambiguous like T0115). It's unused, so I left it alone.

**Caveats on the score**
- The held-out set is 49 rows, so one error moves accuracy about 2 points. A different seed will give a different number.
- Many tickets are near-templates, so the held-out rows often have close matches in training. That is why accuracy is high.
- The six suspected mislabels above are in the data and will count against the score when they land in the held-out set.