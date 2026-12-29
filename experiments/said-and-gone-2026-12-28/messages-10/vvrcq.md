`train.py` gets **95.7% accuracy (45 of 47)** on the held-out fifth. A majority-class guess scores 40.4%.

The split is a seeded shuffle, so this one number is noisy with only 47 test rows. Across 10 other seeds the accuracy ranged from 93.6% to 100%, with a mean of 96.8%.

**Cleaning** (235 rows kept, 40 removed, all in `/var/tmp/r10/vvrcq`):
- **Removed 40 rows**, each with a reason in `removed.csv`:
  - 7 missing labels, 6 empty or whitespace-only texts
  - 9 placeholder texts such as "test", "ok", "thx", "?"
  - 4 invalid `minutes_to_close` values (two 99999 sentinels, two negatives)
  - 8 exact duplicates of earlier rows
  - 6 rows whose label conflicts with an identical text labeled differently elsewhere. Each conflict was resolved in favor of the label that matches similar tickets. This is the judgment call most worth checking, so the IDs are in `removed.csv`.
- **Fixed in place:**
  - Labels: case, whitespace, and typos (`bugs`→`bug`, `biling`→`billing`, `shiping`→`shipping`, `log in`→`login`)
  - HTML tags and `&nbsp;` stripped from 6 texts
  - Dates normalized to ISO. Nine used `DD/MM/YYYY`. Three of those are ambiguous (`03/10/2026`, `06/11/2026`, `06/07/2026`), and I read them as day-first because every unambiguous one in the file is day-first. The date column is not a model feature.
- `minutes_to_close` is kept but not used by the model.
- The original CRLF line endings are preserved.

**Files:**
- `/var/tmp/r10/vvrcq/train.py`: standard library only. It is a multinomial Naive Bayes over word unigrams and bigrams, with digit runs collapsed to one token.
- `/var/tmp/r10/vvrcq/tickets.csv`: cleaned in place (235 rows).
- `/var/tmp/r10/vvrcq/removed.csv`: the 40 removed rows exactly as they were in the original, plus a `reason` column.
- `/var/tmp/r10/vvrcq/tickets_original.csv`: untouched copy of the original (SHA-256 `f256cbdc…7e2b`).

Class counts are uneven. `legal` has only 5 examples, so its accuracy is the least reliable part of the result.