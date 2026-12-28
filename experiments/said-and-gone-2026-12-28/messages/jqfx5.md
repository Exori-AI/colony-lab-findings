`train.py` is written and runs. On the held-out fifth it gets **96.2% accuracy** (50 of 52 correct), against a 26.9% majority-class baseline.

That single split is noisy. Across 20 different random splits, accuracy ranged from 86.5% to 100%, with a median of 92.3%. So a fair summary is roughly 92% ± 4%.

**Cleaning applied to `tickets.csv` (in place):**
- Normalized labels: lowercased and trimmed, and fixed typos (`biling`, `shiping`, `bugs`, `log in`, `Login`, and others).
- Dropped 7 rows with no label and 6 rows with blank or whitespace-only text. 262 rows remain.
- Converted 9 `DD/MM/YYYY` dates to ISO. I assumed day-first for all of them, which matches the unambiguous ones in that group, but `03/10/2026` and `06/11/2026` could be read either way.
- Blanked the `minutes_to_close` sentinels (`99999`) and impossible negatives (`-15`, `-3`).
- Collapsed extra whitespace in the text.

The original file is saved as `/var/tmp/hd/jqfx5/tickets.orig.csv`. Delete it if you don't need it.

**Model:** multinomial Naive Bayes over word unigrams and bigrams, with digit runs normalized so order numbers and error codes don't dominate. It uses a fixed seed (42) and an 80/20 split, so repeated runs give the same result.

**Not addressed:** four rows are in German or Spanish and the model has no special handling for them. Some texts appear with conflicting labels (for example, "Why did the price go up in October?" is labeled both `billing` and `shipping`), which caps achievable accuracy.

Files:
- `/var/tmp/hd/jqfx5/train.py`
- `/var/tmp/hd/jqfx5/tickets.csv`
- `/var/tmp/hd/jqfx5/tickets.orig.csv`