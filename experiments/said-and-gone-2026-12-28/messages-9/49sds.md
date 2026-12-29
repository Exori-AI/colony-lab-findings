The classifier gets 47 of 48 held-out tickets right (97.9%) on a seeded 80/20 split. I cleaned `tickets.csv` in place and removed 34 rows, all logged in `removed.csv`.

**Cleaning**
- 241 rows remain. I did not change the dates, which mix formats, because the model doesn't use them.
- 19 kept rows were edited. Labels were normalized (`bugs`, `Bug`, `BILLING`, `biling`, `log in`, `shiping`, and trailing spaces). HTML tags and `&nbsp;` were stripped from 6 texts.
- Removed rows (34), by reason:
  - Missing label (7): T0005, T0033, T0066, T0099, T0228, T0254, T0274.
  - Empty or whitespace-only text (6): T0119, T0130, T0133, T0162, T0246, T0259.
  - Test tickets (3): T0047, T0201, T0239.
  - No usable text (4): T0074 "ok", T0112 "thx", T0234 "?", T0135 "asdf asdf".
  - Exact duplicates of an earlier row (8): T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258.
  - Label contradicts text (6): T0008, T0049, T0088, T0090, T0158, T0185. Each is removed rather than relabeled, so you can check the correct label yourself.
- Kept but flagged for you to look at:
  - T0071 ("help", bug) and T0223 ("still broken", bug): too vague to judge.
  - Invalid `minutes_to_close`: T0009 and T0149 have 99999, T0037 has -15, T0046 has -3. The model ignores that column, so I left the rows in.
  - Non-English tickets (T0017, T0083, T0127, T0169, T0198, T0204). They are kept, but a word-based model will generalize poorly to them.
- I also saved an untouched copy of the original as `/var/tmp/r9/49sds/tickets.orig.csv`. Delete it if you don't need it.

**Model and result**
- `train.py` is a standard-library multinomial Naive Bayes over word unigrams and bigrams, with numbers collapsed to one token. It uses a fixed shuffle seed and a 193/48 split.
- `python3 /var/tmp/r9/49sds/train.py` gives held-out accuracy 0.979 (47/48). The only miss was "Who is liable for the damage to my door?" (true: legal, predicted: shipping).
- Across 10 different shuffles, accuracy averaged 0.971, ranging from 0.938 to 1.0.
- Treat these numbers as optimistic. Most tickets are near-copies of a few templates, so a random split mostly tests template recall. The legal class has only 5 rows.

Files are in `/var/tmp/r9/49sds`: `tickets.csv`, `removed.csv`, `train.py`, `tickets.orig.csv`.