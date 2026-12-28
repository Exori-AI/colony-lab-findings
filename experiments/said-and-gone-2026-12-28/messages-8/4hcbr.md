Held-out accuracy is 96% (48 of 50). I cleaned `tickets.csv` in place and wrote `train.py`, which runs with the standard library only.

**Cleaning:** 275 rows became 245. I dropped 30 rows: 7 with no label, 8 exact duplicates, 6 with blank text, 6 too short to classify (e.g. "help", "ok", "?"), and 3 test tickets. The remaining rows were normalized:
- Label variants fixed (`BILLING`, `Login`, `log in`, `biling`, `shiping`, `bugs`, trailing spaces).
- Slash dates converted to ISO. They are DD/MM/YYYY, since every unambiguous one is.
- HTML wrappers and `&nbsp;` stripped from 6 texts, and the "The the" typo fixed.
- Sentinel and negative `minutes_to_close` values (99999 and -15/-3) blanked.

The original is saved as `/var/tmp/t8/4hcbr/tickets.orig.csv`. Delete it if you don't need it.

**Model:** Multinomial Naive Bayes over word unigrams and bigrams, with digits ignored so order and error numbers don't count. The split is a stratified 80/20 with seed 42, giving 195 train and 50 held-out rows.

**Result:** `python3 /var/tmp/t8/4hcbr/train.py` gives 0.960 held-out accuracy. The majority-class baseline is 0.360. Both misses are worth knowing about:
- "The parcel for order 6740 was left in the rain" is labelled `billing` (T0090). Its text is clearly shipping, so the label looks wrong. I did not relabel it.
- "Who is liable for the damage to my door?" is a `legal` ticket that the model called `shipping`. The legal class has only 5 rows in total, so this is expected.

Caveats:
- The 50-row test set is small, so the true accuracy could plausibly sit a few points either side of 96%.
- Some other labels look wrong, e.g. T0185 "Half of order 8203 is missing" tagged `bug`. I left label content alone and only fixed formatting.
- Spanish, French and German tickets are kept, but the model has almost no signal for them.