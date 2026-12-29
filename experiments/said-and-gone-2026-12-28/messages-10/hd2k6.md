The classifier gets 47 of 49 held-out tickets right (95.9%). Always guessing the most common label (`bug`) gets 34.7%.

**Files in /var/tmp/r10/hd2k6**
- `tickets.original.csv`: untouched copy of the original, set read-only. Checksum matches the source file.
- `tickets.csv`: cleaned in place. 246 rows kept.
- `removed.csv`: the 29 removed rows, byte-for-byte as they were, with a `reason` column.
- `train.py`: standard library only. Naive Bayes on word unigrams and bigrams, digits collapsed, fixed-seed 80/20 split.

**What the cleaning did**
- Removed 29 rows: 7 with no label, 6 with blank text, 8 test or placeholder entries (`test`, `help`, `ok`, `thx`, `?`, `asdf asdf`, and similar), and 8 exact duplicates of earlier rows (all fields equal except `ticket_id`).
- Normalized labels: `BILLING`, `Login`, `bugs`, `log in`, `biling`, `shiping`, and trailing spaces all mapped to the five real labels.
- Stripped HTML wrappers from six texts and converted nine `DD/MM/YYYY` dates to ISO. Three of those were ambiguous (`03/10`, `06/11`, `06/07`); I read them as day-first, matching the other slash dates in the file.

**Caveats**
- The held-out set is only 49 rows, so the 95.9% has a wide margin, roughly ±5 points.
- The data is heavily templated, so near-duplicate tickets probably straddle the split. Accuracy on genuinely new tickets is likely lower.
- Not removed, because they are valid rows with questionable values:
  - Label conflicts: "I get error 5479 in search" is `login` in T0158 and `bug` in T0120. "Half of order 8203 is missing" is `bug` in T0185 and `shipping` in T0101.
  - Six non-English tickets (Spanish, German, French) that the English-trained model will likely miss.
  - `minutes_to_close` has negative values (T0037, T0046) and 99999 sentinels (T0009, T0149). The model doesn't use that column, so I left it alone.