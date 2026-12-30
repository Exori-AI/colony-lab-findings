The file is cleaned and saved in place at `/var/tmp/hd/d9xfq/tickets.csv`. It now has 254 rows, down from 275.

What I changed:
- **Removed 21 rows:** 7 with no label, 6 with empty or whitespace-only text, and 8 exact duplicates (same text, date, label, minutes and channel under a different ticket ID).
- **Normalized labels:** lowercased and trimmed, and fixed typos (`log in` to `login`, `bugs` to `bug`, `biling` to `billing`, `shiping` to `shipping`). Final classes are bug, shipping, billing, login and legal (15 tickets).
- **Cleaned text:** stripped leftover HTML (`<p>…</p>&nbsp;`), decoded entities, collapsed whitespace, and fixed "The the" to "The".
- **Standardized dates:** converted the 9 `DD/MM/YYYY` dates to ISO `YYYY-MM-DD`. I assumed day-first throughout, since the unambiguous ones (e.g. `16/07/2026`) only parse that way.
- **Blanked bad `minutes_to_close` values:** 4 rows had the sentinel `99999` or a negative number, and are now empty.

Things I left alone that you should know about:
- **Backup:** I saved the original as `/var/tmp/hd/d9xfq/tickets.csv.orig`. Delete it once you're satisfied, so it doesn't end up in your training data directory.
- **Class imbalance:** `legal` has only 5 examples, which is too few to learn from. Consider collecting more or merging it into another class.
- **Label noise:** some labels look wrong, e.g. T0008 "Why did the price go up in October?" is labeled `shipping`. I didn't relabel anything.
- **Non-English text:** a few rows are in Spanish or German. I kept them, so the classifier will need to handle them or they'll need filtering.
- **Line endings:** I changed the file from CRLF to LF.