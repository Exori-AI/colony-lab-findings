The classifier gets 48 of 49 held-out tickets right (**98.0%**). That's from one 49-row split, and the tickets are heavily templated, so expect lower accuracy on genuinely new phrasing.

**Files in /var/tmp/r10/96bjs**
- `tickets.orig.csv`: untouched copy of the original, set read-only.
- `tickets.csv`: cleaned in place. 247 rows remain, with the original CRLF line endings.
- `removed.csv`: the 28 removed rows, as they were, plus a `reason` column.
- `train.py`: Naive Bayes on word unigrams and bigrams, standard library only. It shuffles with seed 0 and holds out the last 20%. Running it twice gives the same result.

**What I changed**
- **Removed 28 rows:**
  - 8 exact duplicates of earlier rows, ignoring ticket_id.
  - 7 rows with no label.
  - 6 rows with empty or whitespace-only text.
  - 7 rows of test or placeholder text ("test", "ok", "thx", "asdf asdf", "?", and so on).
- **Normalized labels:** `bugs`, `Bug`, `log in`, `Login`, `biling`, `shiping`, `BILLING`, `SHIPPING`, `Shipping`, `Billing`, and trailing-space variants now map to `bug`, `login`, `billing`, or `shipping`.
- **Stripped HTML:** removed `<p>` tags and `&nbsp;` from six ticket texts.

**Kept, but you should look at these**
- **Suspected mislabels (text clearly points elsewhere):**
  - T0008 "price went up" labeled shipping.
  - T0049 "invoice wrong amount" labeled bug.
  - T0088 "code by text message" labeled bug.
  - T0090 "parcel left in the rain" labeled billing.
  - T0158 "error in search" labeled login.
  - T0185 "half of order missing" labeled bug.
- **Unclear text:** T0071 ("help", bug) and T0223 ("still broken", bug).
- **Odd `minutes_to_close` values (not used by the model):** T0009 and T0149 have 99999, T0037 has -15, T0046 has -3.

**Not changed**
- Mixed date formats, such as `16/07/2026` alongside ISO dates. The model doesn't use dates, and some day/month orders are ambiguous.
- Six non-English tickets (Spanish, German, French). They are kept, but the model has no specific handling for them.