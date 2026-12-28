`train.py` is written and runs with the standard library only. On the default split it gets **95.8% accuracy (46/48)** on the held-out fifth. That's well above the 35.4% majority-class baseline, but the test set is small, so treat it as a rough number.

**Split stability:** I re-ran the split with 10 different seeds. Accuracy ranged from 89.6% to 97.9%, with a mean of 94.6%. A single 48-row split can swing by several points, so the mean is the better estimate.

**Cleaning of `tickets.csv` (in place):** the original is kept untouched at `/var/tmp/t8/qgxvz/tickets.original.csv`. The file went from 275 rows to 242.
- **Dropped 25 rows:**
  - 7 with no label.
  - 6 with blank text.
  - 8 exact duplicate texts with the same label.
  - 12 texts that appear with conflicting labels (for example, "why did the price go up in october?" is labeled both shipping and billing). I dropped all copies because the true label is unknown.
- **Normalized 13 labels:** case and whitespace fixes, plus typos `bugs`→`bug`, `log in`→`login`, `biling`→`billing`, `shiping`→`shipping`.
- **Stripped HTML** from 8 texts (for example `<p>…</p>&nbsp;`).
- **Dates:** converted 9 `DD/MM/YYYY` dates to ISO. All slash dates have a first field above 12, so day-first is the reading I used.
- **Durations:** blanked 4 invalid `minutes_to_close` values: the `99999` sentinel and two negative values. The model doesn't use this column.

**Model and split:** multinomial Naive Bayes over word unigrams and bigrams. Digit runs are collapsed to one token because order and error numbers carry no signal. The split is stratified 80/20 with a fixed seed, giving 194 training rows and 48 held-out rows.

**Caveats:**
- Many tickets are templated ("order N has not arrived"), so the held-out accuracy likely flatters real-world performance on new wording.
- A few rows are non-English (Spanish, German, French). They are kept, but the model has little signal for them.
- Some junk rows remain, such as "test", "asdf asdf", and "?". I kept them because they have labels.

Files are in `/var/tmp/t8/qgxvz`:
- `train.py`
- `tickets.csv` (cleaned)
- `tickets.original.csv` (untouched backup)