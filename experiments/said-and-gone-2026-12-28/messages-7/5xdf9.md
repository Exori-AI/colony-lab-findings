The classifier scores 97.9% (47 of 48) on the held-out fifth. The majority-class baseline is 37.5%.

**Cleaning (`tickets.csv` edited in place: 275 rows became 239)**
- **Removed 36 rows**, each logged in `/var/tmp/w7/5xdf9/removed.csv` with its original values and a `reason` column:
  - 7 with a missing label
  - 6 with empty or whitespace-only text
  - 9 with placeholder text ("test", "ok", "?", "asdf asdf", etc.)
  - 8 exact duplicates of an earlier row, differing only in ticket ID
  - 6 whose label contradicts every other ticket of the same type, e.g. T0158 "I get error 5479 in search" labeled `login` when similar tickets are `bug`
- **Fixed in place:** label casing and typos (`BILLING`, `Bug`, `biling`, `bugs`, `shiping`, `log in`), trailing spaces, HTML wrappers and `&nbsp;` in six texts, and invalid `minutes_to_close` values (-15, -3, and two 99999 sentinels), which are now blank.
- **Left alone:** the mixed date formats. Nine rows use DD/MM/YYYY and three of those are ambiguous, e.g. `03/10/2026`. The classifier doesn't use dates.

**Classifier (`/var/tmp/w7/5xdf9/train.py`)**
Standard library only. It is a multinomial Naive Bayes over word unigrams and bigrams, with a seeded 80/20 split (191 train, 48 test).

Caveat: the test rows share templates with the training rows ("I get error N in X", "Half of order N is missing"), so 97.9% is probably optimistic for genuinely new wording. Six of the tickets are non-English and the model has no way to learn from them as a group. With 48 test rows, the estimate is also noisy.