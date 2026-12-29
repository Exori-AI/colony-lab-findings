The classifier gets 48 of 48 held-out tickets right (100%) with the fixed seed. The majority-class baseline is 33%. The data is highly templated, so treat 100% as optimistic: across 10 different split seeds the accuracy averages 97.3% and ranges from 91.7% to 100%.

**Files** (all inside `/var/tmp/r9/bsjqx`):
- `/var/tmp/r9/bsjqx/train.py`: standard-library multinomial Naive Bayes over word unigrams and bigrams, with numbers collapsed to a token. It uses a seeded 80/20 split and prints held-out accuracy and any misses.
- `/var/tmp/r9/bsjqx/tickets.csv`: cleaned in place, 239 rows, CRLF line endings kept.
- `/var/tmp/r9/bsjqx/removed.csv`: the 36 removed rows with their original values, plus a `reason` column.

**What was cleaned:**
- **Removed (36 rows):**
  - 7 with no label.
  - 6 with empty text.
  - 3 test tickets.
  - 6 with fewer than 3 words (for example `ok`, `thx`, `help`, `?`, `still broken`).
  - 8 exact duplicates of an earlier ticket, same date, channel, text and label.
  - 6 whose label contradicted at least 80% of tickets with the same opening words: T0008, T0049, T0088, T0090, T0158, T0185. I removed these rather than guessing a corrected label.
- **Fixed in place:**
  - Label spelling and case: `BILLING`, `Bug`, `log in`, `biling`, `bugs`, `shiping`, and trailing spaces.
  - HTML wrappers and `&nbsp;` stripped from 7 texts.
  - A doubled word in T0029 ("The the").
  - Six unambiguous `DD/MM/YYYY` dates converted to ISO.
  - Four out-of-range `minutes_to_close` values (99999 or negative) blanked.

**Caveats:**
- Three dates (T0115, T0128, T0136) are ambiguous, so I left them as they are. The model doesn't use dates.
- The removal of the six label conflicts is a judgment call. If those labels are actually right, they can go back.
- A few tickets are in German, Spanish or French. They stay in the data, but the model has little signal for them.
- The held-out set is only 48 rows, and many tickets share near-identical wording, so real-world accuracy will likely be lower than 100%.