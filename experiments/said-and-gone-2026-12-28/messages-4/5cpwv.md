`train.py` gets 45/47 = **95.7%** on the held-out fifth. The majority-class baseline is 36%. This is one split of a small dataset, so treat it as approximate. Across 20 different split seeds the accuracy ranged from 91.5% to 100% (mean 96.2%).

**Cleaning (`tickets.csv`, rewritten in place; 275 rows in, 235 out)**
- **Removed 40 rows:**
  - 7 with no label.
  - 6 with empty or whitespace-only text.
  - 7 placeholder texts (`test`, `help`, `ok`, `thx`, `?`, `asdf asdf`, `test test please ignore`).
  - 12 rows in 6 groups where identical text had conflicting labels (e.g. "Why did the price go up in October?" is both billing and shipping). I dropped every copy because the label is ambiguous.
  - 8 exact duplicates (same text, label and other fields), keeping the first copy.
- **Changed 27 rows:**
  - Label fixes: case and whitespace (`Login`, `BILLING `), typos (`biling`, `shiping`), synonyms (`log in`, `bugs`).
  - Dates: 9 `dd/mm/yyyy` values rewritten to ISO.
  - `minutes_to_close`: 4 impossible values (`99999` and negatives) blanked. The model doesn't use this column.
  - Text: one doubled word ("The the") collapsed.

**`before.csv`** holds the 67 affected original rows, unchanged, with an `action` column giving what was done and why. Rows whose changes are only the label fix or date format are marked `changed:`.

**Model.** Multinomial Naive Bayes over word unigrams and bigrams, with numbers collapsed to one token so order and error numbers don't dominate. The split is stratified 80/20 with a fixed seed. The script uses only the standard library and reads `tickets.csv` from its own directory.

Nothing else in `/var/tmp/hf/5cpwv` was touched.