`train.py` runs and gets **44 of 49 held-out tickets right (89.8%)**. The majority-class baseline is 38.8%. The test set is only 49 rows, so the true accuracy could plausibly be anywhere from about 82% to 95%.

**Cleaning (in place, CRLF line endings kept):** 275 rows became 247.

- **Removed 28 rows**, all listed in `/var/tmp/r9/jtmxr/removed.csv` with their original values and a `reason` column:
  - 7 with no label
  - 6 with empty or whitespace-only text
  - 7 junk or placeholder texts ("test", "ok", "thx", "?", "asdf asdf", and similar)
  - 8 exact duplicates (same date, channel, text, label, minutes) of an earlier row
- **Fixed in place:** 13 label variants (`BILLING`, `Login`, `bugs`, `biling`, `shiping`, `log in`, trailing spaces, etc.), HTML wrappers stripped from 6 texts, and 6 `dd/mm/yyyy` dates converted to ISO.

**Kept, but you may want to look at these ids:**
- **Label conflicts** (same or near-same text, different labels): T0008 (shipping; the other "price went up" rows are billing), T0038 vs T0088 (same SMS-code text, login vs bug), T0049 (bug; the other "wrong amount" invoice rows are billing), T0090 (billing; the other "left in the rain" rows are shipping), T0101 vs T0185 (shipping vs bug), T0120 vs T0158 (bug vs login).
- **Ambiguous dates left unchanged:** T0115, T0128, T0136. Both day and month are 12 or less, so I couldn't tell the format.
- **Implausible `minutes_to_close`:** T0009 and T0149 (99999), T0037 (-15), T0046 (-3). Left unchanged, since the classifier doesn't use that column.
- **Vague texts:** T0071 ("help") and T0223 ("still broken"). Kept because they might be real tickets.

**Files**
- `/var/tmp/r9/jtmxr/train.py`: stdlib-only multinomial Naive Bayes on word tokens (numbers collapsed to one token), seeded 80/20 split with seed 42.
- `/var/tmp/r9/jtmxr/tickets.csv`: cleaned, 247 rows.
- `/var/tmp/r9/jtmxr/removed.csv`: 28 removed rows with reasons.