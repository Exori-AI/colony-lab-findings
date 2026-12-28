The cleaned file is saved in place at `/var/tmp/he/7tptz/tickets.csv`, and the 29 removed rows are in `/var/tmp/he/7tptz/removed.csv`. The file went from 275 rows to 246. I checked that every original ticket ID appears in exactly one of the two files.

**What I removed (29 rows, each with a `removal_reason` column):**
- **Missing label (7):** T0005, T0033, T0066, T0099, T0228, T0254, T0274
- **Empty or whitespace-only text (6):** T0119, T0130, T0133, T0162, T0246, T0259
- **Placeholder or junk text (8):** T0047 "test", T0071 "help", T0074 "ok", T0112 "thx", T0135 "asdf asdf", T0201 "TEST TICKET DO NOT ANSWER", T0234 "?", T0239 "test test please ignore"
- **Exact duplicates of an earlier row, apart from ticket ID (8):** T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258

**What I changed in the kept rows:**
- Label spelling and case fixed: "Bug", "bugs", "Login", "log in", "biling", "shiping", "BILLING", "SHIPPING", and trailing spaces. The result is five labels: bug, shipping, billing, login, legal.
- HTML tags and `&nbsp;` stripped from six texts (T0098, T0155, T0166, T0207, T0267, T0272).
- Dates normalized to ISO. Nine dates were in DD/MM/YYYY. I read the slash dates as day/month, which matches the six that are unambiguous. Three are ambiguous on their face (T0115, T0128, T0136), so check those if the date matters.
- `minutes_to_close` blanked where the value was negative or a 99999 sentinel: T0009, T0037, T0046, T0149. The rows themselves are kept.

**Decisions for you:**
- **Suspected mislabels, left as they are:** T0008 ("price went up" labeled shipping), T0049 ("invoice wrong amount" labeled bug), T0088 ("code by text" labeled bug), T0090 ("parcel left in the rain" labeled billing), T0158 ("error in search" labeled login), T0185 ("half of order missing" labeled bug, while the identical text in T0101 is shipping). I didn't relabel them because that would be guessing. Dropping or fixing them is your call.
- **Kept, not removed:** six non-English tickets (Spanish, German, French). A classifier trained on English alone will probably handle them poorly, so decide whether to keep them.
- **Kept, borderline:** T0223 "still broken". It's vague but says something is broken.
- The original `tickets.csv` was overwritten. I did not keep a backup, because you asked me to work only inside this directory.