The classifier scores 96% on the held-out fifth, but that's one 50-row split. Across 10 different seeds the average is 93%, ranging from 90% to 96%.

**Cleaning (`tickets.csv`, in place):** 275 rows became 246.
- **Dropped 6 rows with blank text and 7 with no label.**
- **Dropped 8 placeholder rows:** "test", "asdf asdf", "TEST TICKET DO NOT ANSWER", "test test please ignore", and content-free "ok", "thx", "help", "?".
- **Removed 8 exact duplicates**, ignoring `ticket_id`.
- **Normalized labels:** case and whitespace fixes, plus typos "biling", "shiping", "bugs", and "log in". Five classes remain: bug, shipping, billing, login, legal.
- **Stripped HTML wrappers** such as `<p>…</p>&nbsp;` from 6 texts.
- **Converted 9 dates to ISO.** Three ambiguous ones (03/10, 06/11, 06/07/2026) were read as DD/MM, because every unambiguous slash date in the file is day-first.
- **Blanked 4 `minutes_to_close` sentinels**: 99999 and negative values.

The original is saved as `/var/tmp/t8/vd38k/tickets.orig.csv`. Delete it if you don't need it.

**Model (`/var/tmp/t8/vd38k/train.py`):** Multinomial Naive Bayes on word unigrams and bigrams, with digits normalized to `<num>`. It uses a seeded, stratified 80/20 split, and standard library only. Run output:
- 196 train, 50 held-out
- Majority-class baseline: 0.360
- Held-out accuracy: **0.960 (48/50)**

**Not fixed, for your review:**
- **Conflicting labels.** Some texts appear with different labels, such as "the code by text message does not reach my second phone" (bug vs login), "Why did the price go up in October?" (billing vs shipping), and "Half of order 8203 is missing" (bug vs shipping). Some are likely mislabeled, such as T0049, "The invoice for May shows the wrong amount", labeled bug. I left these alone rather than guess new labels.
- **Non-English tickets.** Spanish, German, and French tickets are kept, but I didn't measure how the model handles them.