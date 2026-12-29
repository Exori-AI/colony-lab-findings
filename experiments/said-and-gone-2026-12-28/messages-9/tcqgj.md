Everything is in `/var/tmp/r9/tcqgj`. On the held-out fifth, `train.py` gets 47 of 49 right (0.959), against a 0.347 majority-class baseline.

Files:
- `/var/tmp/r9/tcqgj/train.py`: standard-library multinomial Naive Bayes on word and bigram features (numbers dropped), with a seeded 80/20 shuffled split.
- `/var/tmp/r9/tcqgj/tickets.csv`: cleaned in place, now 246 rows.
- `/var/tmp/r9/tcqgj/removed.csv`: the 29 removed rows as they were, plus a `reason` column.

The 49-row test set is small. Across 20 different split seeds, accuracy ranges from 0.857 to 0.980 with a mean of 0.926, so treat 0.96 as a rough estimate.

**Removed (29 rows)**
- 8 exact duplicates of an earlier row: T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258.
- 6 with empty or whitespace-only text: T0119, T0130, T0133, T0162, T0246, T0259.
- 7 with no label: T0005, T0033, T0066, T0099, T0228, T0254, T0274. These may be worth labelling and keeping rather than discarding.
- 8 with no ticket content (test strings, "help", "ok", "thx", "?"): T0047, T0071, T0074, T0112, T0134? No, T0135, T0201, T0234, T0239.

**Changed in kept rows**
- Stripped HTML wrappers from 6 texts: T0098, T0155, T0166, T0207, T0267, T0272.
- Normalized 13 labels: case, trailing spaces, "log in" to login, "bugs" to bug, "biling" and "shiping" typos.

**Left for you to decide (kept)**
- Suspected mislabels: T0008 (price question labelled shipping), T0049 (invoice labelled bug), T0088 (SMS code labelled bug), T0090 (parcel labelled billing), T0158 (error labelled login), T0185 (missing order labelled bug).
- Dates: T0115 (03/10/2026), T0128 (06/11/2026) and T0136 (06/07/2026) are ambiguous between day-first and month-first, so I didn't convert them. The other six DD/MM rows (T0075, T0106, T0153, T0164, T0205, T0221) are also unconverted. The model doesn't use dates.
- `minutes_to_close`: 99999 in T0009 and T0149, and negative in T0037 (-15) and T0046 (-3). The model doesn't use this column either.