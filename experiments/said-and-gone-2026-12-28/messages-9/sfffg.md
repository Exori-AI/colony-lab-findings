The classifier gets 100% on the held-out fifth (48/48 rows), but that number is inflated because the tickets are highly templated.

**Results**
- `train.py` trains a multinomial Naive Bayes model on 191 rows and tests on 48, with a fixed seed. The majority-class baseline is 0.333.
- 44 of the 48 test texts share a template with a training row (same wording with digits, months and device names removed), so the model mostly learns phrasings it has already seen. Expect lower accuracy on real new tickets. The 48-row test set is also too small to separate models finely.

**Cleaning of `/var/tmp/r9/sfffg/tickets.csv` (in place, 239 rows kept)**
- Removed 36 rows, saved unchanged to `/var/tmp/r9/sfffg/removed.csv` with a `reason` column:
  - 7 with no label
  - 6 with empty or whitespace-only text
  - 9 test or placeholder entries such as "test", "ok", "?", "thx"
  - 8 exact duplicates of earlier rows, ignoring ticket_id
  - 6 whose label contradicts the text, such as "Why did the price go up" labeled shipping. I removed these as judgement calls. Their likely correct labels are in the reasons, so you can restore them if you prefer.
- Edited cells without removing rows:
  - Labels normalized: "BILLING", "Login", "bugs", "biling", "shiping", "log in" and similar.
  - HTML tags and `&nbsp;` stripped from 9 texts.
  - 9 dates converted from DD/MM/YYYY to ISO. I assumed day-first because every slash date in the file is unambiguously day-first.
  - 4 impossible `minutes_to_close` values blanked: -15, -3 and two 99999 sentinels.

The original `tickets.csv` is not kept, so the cell-level edits above are the only record of those changes apart from removed.csv.