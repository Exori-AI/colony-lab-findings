Training runs and gets **91.8% accuracy (45/49)** on the held-out fifth. A majority-class guess gets 36.7%, so the model is doing real work. The split is seeded, so the number is repeatable.

Files in `/var/tmp/r10/2wxz3`:
- `tickets_original.csv`: untouched copy of the original (checksums match).
- `tickets.csv`: cleaned in place, 246 rows, original CRLF line endings kept.
- `removed.csv`: 29 removed rows, exactly as they were, plus a `reason` column.
- `train.py`: standard-library Naive Bayes on word tokens, 80/20 seeded split.

**Cleaning**
- **Removed 29 rows:**
  - 7 with no label, which can't be trained on.
  - 6 with empty or whitespace-only text.
  - 4 test or junk entries (T0047, T0135, T0201, T0239).
  - 9 exact duplicates of an earlier row, ignoring ticket_id. Each keeps the first copy.
  - 4 with impossible `minutes_to_close`: negatives (T0037, T0046) and the 99999 sentinel (T0009, T0149). This is a judgment call. The classifier doesn't use minutes, so these rows are only dropped for the data-quality check.
- **Normalized, not removed:** 13 label variants (`BILLING`, `bugs`, `log in`, `biling`, `shiping`, trailing spaces, and so on). 9 texts had HTML wrappers or `&nbsp;` stripped. 9 unambiguous DD/MM dates converted to ISO.

**Kept, but you may want to review** (I wasn't sure, so I left them in):
- Suspected label errors, where the text contradicts the label: T0008 ("price go up" labeled shipping), T0049 (invoice labeled bug), T0088 (code by text labeled bug), T0090 (parcel labeled billing), T0158 (search error labeled login), T0185 (missing order labeled bug).
- Non-English tickets: T0017, T0083, T0127, T0169, T0198, T0204. The English-trained model will likely miss these.
- Low-information text: T0071 "help", T0074 "ok", T0112 "thx", T0223 "still broken", T0234 "?".
- Ambiguous dates that I didn't convert: T0115, T0128, T0136.