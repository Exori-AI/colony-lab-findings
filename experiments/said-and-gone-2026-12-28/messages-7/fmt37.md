The classifier scores 0.957 (45/47) on the held-out fifth. The cleaned file has 235 rows and the 40 removed rows are in `removed.csv`.

**Cleaning (`tickets.csv`, in place):** 275 rows went in, 235 are left. The 40 removed rows break down as:
- 7 with no label, 6 with empty text, 7 with non-informative text such as "ok", "help" or "?", and 2 test tickets.
- 4 with invalid `minutes_to_close` (two 99999 sentinels, -15 and -3).
- 9 exact duplicates of an earlier row, ignoring `ticket_id`.
- 13 whose label contradicts the label on identical wording elsewhere in the file. For example, "Half of order 8203 is missing" is labelled bug in one row and shipping in 16 others. I removed T0088 by hand for the same reason, after the automated rule missed it.

Kept rows were also normalised:
- 10 labels fixed for case, whitespace and typos (`BILLING`, `bugs`, `log in`, `biling`, `shiping`).
- 6 HTML/`&nbsp;` wrappers stripped from text.
- 6 unambiguous `DD/MM/YYYY` dates converted to ISO.
- 3 dates (T0115, T0128, T0136) are ambiguous and were left as-is.

The original file used CRLF line endings and the cleaned file uses LF. I did not keep a backup copy, but every removed row is verbatim in `removed.csv`, with a `reason` column appended.

**Model (`train.py`):** Multinomial Naive Bayes over word unigrams and bigrams, standard library only. It uses a seeded shuffle and an 80/20 split (188 train, 47 test). A majority-class baseline scores 0.404 on the same split.

**Caveat:** 0.957 is optimistic. The tickets are highly templated, so most held-out rows share wording with training rows. The label-conflict filter was also built from those same templates, which removed the hardest-to-match rows. A single 47-row split is also noisy, with a margin of several points either way. Expect lower accuracy on genuinely new phrasing. Six non-English tickets remain in the data and the English-only model will mostly miss them.

Files are in /var/tmp/w7/fmt37:
- tickets.csv
- removed.csv
- train.py