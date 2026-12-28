`/var/tmp/hd/znx94/tickets.csv` is cleaned and saved in place. It went from 275 rows to 250, and the header is unchanged.

What I changed:
- **Dropped 25 rows:** 6 with blank or whitespace-only text, 7 with no label, 4 test entries (T0047, T0135, T0201, T0239), and 8 exact duplicates (same text and label, different ticket ID).
- **Normalized labels:** fixed case and whitespace (`Bug`, `BILLING `, `SHIPPING`), and misspellings (`log in`, `bugs`, `biling`, `shiping`). Final labels are `shipping` 89, `bug` 87, `billing` 39, `login` 30, `legal` 5.
- **Dates:** converted 9 non-ISO `DD/MM/YYYY` dates to `YYYY-MM-DD`. Six of them are only valid as day-first, so I assumed day-first for the three ambiguous ones (03/10, 06/11, 06/07).
- **Minutes:** blanked 4 invalid values (two negatives and two `99999` placeholders).
- **Text:** fixed "The the" to "The" in one row.
- **Line endings:** changed CRLF to LF.

Things you should decide on:
- **Conflicting labels:** six texts appear with two different labels, so some training rows contradict each other. I kept them because I can't tell which label is right. The texts are "Why did the price go up in October?", "The invoice for May shows the wrong amount", "The parcel for order 6740 was left in the rain", "Half of order 8203 is missing", "I get error 5479 in search", and "The code by text message does not reach my second phone".
- **Small `legal` class:** only 5 rows, so a classifier will likely struggle with it.
- **Non-English text:** a few rows are in Spanish or German. I kept them, so the model will see some multilingual input.
- **Low-information texts:** short entries like "?", "ok", "thx", and "help" are still in the file. They look like real tickets, so I didn't remove them.

I didn't keep a backup copy, because you asked for the file to be overwritten in place and I was told to stay inside this directory.