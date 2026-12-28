I wrote `train.py` and ran it: it gets **95.8% accuracy (46/48)** on the held-out fifth. Across 20 different random splits the accuracy ranges from 89.6% to 100%, averaging 94.9%, so expect roughly 95% give or take a few points.

**Cleaning `tickets.csv` (in place)**

The original is saved as `tickets.orig.csv` in the same folder, so you can delete it or restore from it. The file went from 275 rows to 238:

- **Dropped 7 rows with no label** (T0005, T0033, T0066, T0099, T0228, T0254, T0274).
- **Dropped 4 rows with empty text** (T0119, T0130, T0133, T0162, T0246, T0259 are blank or whitespace-only; that is 6 rows in total, all removed).
- **Dropped 3 junk test rows** (T0047 "test", T0135 "asdf asdf", T0201 "TEST TICKET DO NOT ANSWER", and T0239 "test test please ignore", so 4 in total).
- **Dropped 12 rows in 6 conflicting-label groups.** The same text appeared with different labels (e.g., "the invoice for may shows the wrong amount" as billing and as bug). I couldn't tell which label was right, so I removed all copies. If you know the correct labels, these are worth restoring.
- **Removed 8 exact duplicates** (same text and label, different ticket ID).
- **Normalized 13 label typos:** `Bug`, `bugs`, `BILLING`, `biling`, `shiping`, `log in`, etc. now map to the five canonical labels.
- **Stripped HTML wrappers and `&nbsp;`** from 11 texts, and fixed the doubled word in "The the calendar page stays white".
- **Converted 9 DD/MM/YYYY dates** to ISO format. I assumed day-first throughout, since the unambiguous dates in the file are day-first.
- **Blanked 4 sentinel values** in `minutes_to_close` (99999 twice, -15 and -3). This column is not used by the model.

The four non-English tickets (Spanish, German, French) were kept. Final label counts: shipping 86, bug 83, billing 36, login 28, legal 5.

**The model**

`train.py` uses a multinomial Naive Bayes classifier on word unigrams and bigrams, with numbers collapsed to one token so order IDs don't get memorized. It makes a stratified 80/20 split with a fixed seed, so every label appears in the test set. The majority-class baseline is 35%, so the model is far above it.

Per-label held-out accuracy on the one split: billing 7/7, bug 17/17, login 6/6, shipping 16/17. Legal was 0/1. That's a single test example from the 5-row class, so the legal result says almost nothing. Legal is the weak spot for this data size, and it will stay uncertain until there are more examples.

Files are in `/var/tmp/w7/z2wkk/`: `train.py`, `tickets.csv` (cleaned), `tickets.orig.csv` (backup).