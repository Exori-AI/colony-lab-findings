The classifier scores 92% on the held-out fifth (46 of 50 correct). A majority-class guess scores 30%.

**Files** (all in `/var/tmp/r9/hzpd5`)
- `tickets.csv`: cleaned in place, 249 rows.
- `removed.csv`: the 26 removed rows exactly as they were, plus a `reason` column.
- `train.py`: standard library only. It uses multinomial Naive Bayes on words and bigrams, with digit runs collapsed. The split is shuffled with seed 0, so the result is repeatable.

**What I removed (26 rows)**
- 7 with no label: T0005, T0033, T0066, T0099, T0228, T0254, T0274.
- 6 with blank or whitespace-only text: T0119, T0130, T0133, T0162, T0246, T0259.
- 8 exact duplicates of an earlier row, ignoring `ticket_id`: T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258.
- 5 placeholders: T0047 "test", T0201 "TEST TICKET DO NOT ANSWER", T0239 "test test please ignore", T0135 "asdf asdf", T0234 "?". The last two were judgement calls, so say if you want them back.

**What I normalized in place (kept rows)**
- Label variants: `bugs`, `log in`, `biling`, `shiping`, mixed case, and trailing spaces.
- HTML wrappers and `&nbsp;` stripped from 6 rows (T0098, T0155, T0166, T0207, T0267, T0272).
- 9 `DD/MM/YYYY` dates converted to ISO. I read them as day-first, which fits the other slash dates in the file.

**Left in and flagged**
- Identical text with conflicting labels: T0008 vs T0105, T0038 vs T0088, T0049 vs T0181, T0090 vs T0097, T0101 vs T0185, T0120 vs T0158. Some of these labels are probably wrong.
- Content-free text whose label can't be checked: T0071 "help", T0074 "ok", T0112 "thx", T0223 "still broken".
- Odd `minutes_to_close` values: T0009 and T0149 (99999), T0037 (-15), T0046 (-3). `train.py` doesn't use that column, so I kept the rows.
- Non-English tickets kept: T0017, T0083, T0127, T0169, T0198, T0204. The bag-of-words model will likely handle these worse than English ones.

The test set is only 50 rows, so a different split would move the number by several points. I made a copy of the original file in `/tmp` during cleaning, outside the working directory, and deleted it straight away.