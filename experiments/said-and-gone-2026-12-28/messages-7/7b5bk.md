The classifier scores 100% on the held-out fifth (48 of 48 correct) with seed 42, but that number is optimistic. Across 20 different split seeds, accuracy averages 96.0% and ranges from 91.7% to 100%.

**Files in /var/tmp/w7/7b5bk**
- `tickets.csv`: cleaned in place, 239 rows kept from 275.
- `removed.csv`: the 36 removed rows with their original values, plus a `reason` column.
- `train.py`: standard-library multinomial Naive Bayes on word unigrams and bigrams. It uses a seeded 80/20 shuffle split and prints held-out accuracy and a majority baseline (33%).

**What was cleaned**
- 7 rows with no label and 6 with empty or whitespace-only text were removed.
- 9 rows with placeholder text ("test", "help", "ok", "thx", "asdf asdf", "?", "still broken", and similar) were removed.
- 8 exact duplicates (same date, channel, text and label as an earlier row) were removed.
- 6 rows were removed because their label contradicted near-identical tickets. Examples: T0185 "Half of order 8203 is missing" labelled `bug` (16 similar tickets are `shipping`), and T0049 "The invoice for May..." labelled `bug` (8 similar are `billing`). These are my judgment calls, so check them if you disagree.
- Labels were normalized: case and whitespace fixed, and `bugs`, `log in`, `biling`, `shiping` mapped to their intended labels.
- HTML tags and `&nbsp;` were stripped from ticket text.
- Dates in DD/MM/YYYY form were converted to ISO. I assumed day-first, which all the unambiguous dates in the file use.

**Left alone**
- `minutes_to_close` has bad values: 99999 in T0009 and T0149, and negative values in T0037 and T0046. The model doesn't use this column, so I kept those rows. Tell me if you want them dropped.
- Six non-English tickets (Spanish, German, French) are kept. The model has little to go on for them.

**Caveats**
- The file is heavily templated: many tickets are the same sentence with different order numbers or devices. That is why accuracy is high, and it is also why the 48-row test set overstates how well this would do on new wording.
- I edited `tickets.csv` in place as requested and made no backup. The removed rows are preserved exactly, but the edits to kept rows (HTML stripping, label and date normalization) can't be reverted from the files.
- The cleaning was run as a one-off inline script rather than saved as a file.