`train.py` runs and gets 98% accuracy on the held-out fifth (50 of 51 correct). The split is small and noisy, though: across 20 different split seeds, accuracy ranged from 86% to 98%, with a median of 92%.

**What I did, all in `/var/tmp/t8/q9ghr`:**
- **Original kept:** `tickets.original.csv` is byte-for-byte the input file.
- **`tickets.csv` cleaned in place** (275 rows → 254):
  - Labels: lowercased and trimmed, and fixed typos (`log in`→`login`, `bugs`→`bug`, `biling`→`billing`, `shiping`→`shipping`).
  - Dropped 7 rows with no label and 6 with no text, since they can't be used for training.
  - Dropped 8 exact duplicates (same text and label).
  - Stripped HTML markup such as `<p>…</p>&nbsp;` from the text.
  - Converted 9 `dd/mm/yyyy` dates to ISO format.
  - Blanked the `minutes_to_close` sentinel `99999` and the negative values (4 cells).
  - Line endings changed from CRLF to LF.
- **`train.py`:** standard library only. It trains a multinomial Naive Bayes on word unigrams and bigrams, with digit runs collapsed so order and error numbers don't act as features. It uses a stratified 80/20 split with a fixed seed (203 train, 51 held out).

**Results:**
- Held-out accuracy: 0.980 (50/51). The majority-class baseline is 0.353.
- Per label: shipping 18/18, billing 8/8, login 6/6, legal 1/1, bug 17/18.
- The one miss is T0049, "The invoice for May shows the wrong amount", labeled `bug` but predicted `billing`.

**Things to know:**
- Six texts appear with conflicting labels in the source data, for example "Why did the price go up in October?" is `shipping` in one row and `billing` in another. I left these alone, so some of the remaining error is label noise.
- The legal class has only 5 examples, so its 1/1 says little.