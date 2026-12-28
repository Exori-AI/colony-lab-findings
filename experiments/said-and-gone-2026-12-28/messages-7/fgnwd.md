The classifier scores **93.9% (46/49)** on the held-out fifth, against a 38.8% majority-class baseline. The test set is small, though. Across 20 different shuffles the accuracy ranged from 85.7% to 98.0% (median 93.9%), so treat ~94% as a rough estimate, not a precise figure.

**Cleaning** (`/var/tmp/w7/fgnwd/tickets.csv`, edited in place, CRLF preserved)
- Original saved to `/var/tmp/w7/fgnwd/tickets.orig.csv`. I created this as a safety copy, so you can delete it if you don't want it.
- 275 rows became 252. Dropped:
  - 6 with empty or whitespace-only text
  - 9 test or placeholder tickets (`test`, `help`, `ok`, `thx`, `asdf asdf`, `?`, `still broken`, and the two explicit test entries)
  - 8 exact duplicates (same text and label)
- Stripped HTML wrappers and `&nbsp;` from 6 texts, and fixed the typo "The the calendar".
- Normalized labels: case and trailing spaces, plus `bugs`→`bug`, `biling`→`billing`, `shiping`→`shipping`, `log in`→`login`.
- Converted dates to ISO. The 9 slash-format dates are DD/MM, which matches the unambiguous ones in the file.
- Blanked 4 `minutes_to_close` values that were negative or the 99999 sentinel.
- Kept 7 valid tickets that have no label. `train.py` skips them.

**Not fixed, for you to decide**
- Six texts have conflicting labels, for example "I get error 5479 in search" is labeled both `bug` and `login`. The same goes for "Half of order 8203 is missing" and "Why did the price go up in October?".
- Some labels look wrong, such as "The parcel for order 6740 was left in the rain" marked `billing`.
- Spanish and German tickets are left as they are. The model treats their words as unseen.

**`/var/tmp/w7/fgnwd/train.py`** (standard library only)
- Multinomial Naive Bayes with Laplace smoothing, over lowercase word unigrams and bigrams. Digit runs are collapsed to one token so order numbers and error codes don't dominate.
- Shuffles with seed 42, then holds out 20% (49 of 245) for testing.
- Run with `python3 train.py`. It reads `tickets.csv` from its own directory.