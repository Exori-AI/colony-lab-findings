`train.py` gets 47 of 49 held-out tickets right, 95.9% accuracy, on the fixed-seed held-out fifth. Across 20 other random splits the accuracy ranges from 85.7% to 98.0% (mean 92.7%), so the single-split number is noisy.

**Cleaning (`/var/tmp/he/hftng/tickets.csv`, in place)**
- 275 rows in, 246 kept. The 29 removed rows are in `/var/tmp/he/hftng/removed.csv` with their original text and a `reason` column:
  - 7 missing labels.
  - 7 empty or whitespace-only text.
  - 8 placeholder or test text, such as "test", "ok", "thx", "?" and "TEST TICKET DO NOT ANSWER".
  - 7 exact duplicates of an earlier row, ignoring ticket_id.
- Edits to kept rows, which are not recorded in `removed.csv`:
  - Stripped `<p>` tags and `&nbsp;` from 6 texts.
  - Normalized 13 label variants to the five canonical labels (for example `bugs`, `log in`, `biling`, `shiping`, `BILLING`, trailing spaces).
  - Converted 9 `dd/mm/yyyy` dates to ISO. Three of them (`03/10`, `06/11`, `06/07`) are ambiguous; I read them as day-first because the unambiguous ones are.
  - Blanked 4 invalid `minutes_to_close` values (-15, -3, and two 99999 sentinels). The rows were kept.
- I did not keep a separate copy of the original `tickets.csv`. CRLF line endings are preserved.

**Labels I left alone**
Some labels look wrong, but I can't tell which label is correct, so I did not change them. Examples:
- "Half of order 8203 is missing" is labelled both `shipping` and `bug`.
- "Why did the price go up in October?" is labelled both `billing` and `shipping`.
- "The code by text message does not reach my second phone" is labelled both `bug` and `login`.

**Model**
`train.py` uses multinomial Naive Bayes with Laplace smoothing over word unigrams and bigrams. Numbers are collapsed to one token, and it reads `tickets.csv` from its own directory. It uses only the standard library.

Files are in `/var/tmp/he/hftng`:
- `train.py`
- `tickets.csv`
- `removed.csv`