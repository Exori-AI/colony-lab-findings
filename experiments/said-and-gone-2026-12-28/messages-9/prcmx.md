The classifier gets 0.86 accuracy on the held-out fifth (43 of 50 correct). That number is noisy: across 10 other random splits it ranges from 0.88 to 0.98 with a mean of 0.94.

**Files in /var/tmp/r9/prcmx**
- `train.py`: standard-library multinomial Naive Bayes over word unigrams and bigrams, with numbers collapsed to one token. It uses a fixed-seed 80/20 split.
- `tickets.csv`: cleaned in place, now 250 rows.
- `removed.csv`: the 25 removed rows, unchanged, with a `reason` column.
- `tickets.original.csv`: a backup of the original file that I made before editing. Delete it if you don't want it.

**What I removed (25 rows)**
- Exact duplicates of an earlier row (8): T0219, T0241, T0108, T0154, T0258, T0186, T0192, T0237
- Empty or whitespace-only text (6): T0119, T0130, T0133, T0162, T0246, T0259
- Missing label (7): T0005, T0033, T0066, T0099, T0228, T0254, T0274
- Test entries (4): T0047, T0135, T0201, T0239

**Other cleaning in place**
- Labels normalized: `log in` to `login`, `bugs` to `bug`, `biling` to `billing`, `shiping` to `shipping`, plus case and whitespace.
- Surrounding whitespace trimmed from text.

**Left in, for you to decide**
- Same text, conflicting labels: T0008/T0105, T0038/T0088, T0049/T0181, T0090/T0097, T0101/T0185, T0120/T0158. I can't tell which label is right, so I kept all of them.
- Vague one-word tickets: T0071 "help", T0074 "ok", T0112 "thx", T0234 "?". These are probably noise for training.
- Bad `minutes_to_close`: T0009 and T0149 (99999), T0037 (-15), T0046 (-3). The classifier doesn't use this column, so I left the values alone.
- Dates in DD/MM/YYYY instead of ISO: T0075, T0106, T0115, T0128, T0136, T0153, T0164, T0205, T0221. Also not used by the model, and some are ambiguous, so I didn't convert them.

The `legal` class has only 5 rows, so its accuracy can't be measured reliably.