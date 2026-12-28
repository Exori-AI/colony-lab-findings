The cleaned file is saved in place at `/var/tmp/he/wzjh8/tickets.csv`, and the 33 removed rows are in `/var/tmp/he/wzjh8/removed.csv` with a `reason` column. The original is kept at `/var/tmp/he/wzjh8/tickets.orig.csv` as a backup, since some minutes values were blanked and the original is the only copy of them.

Result: 275 rows in, 242 kept, 33 removed. The file is still CRLF, and the checks I ran (field counts, ids, labels, dates) all pass.

**Removed (33 rows):**
- **Conflicting labels for identical text (12):** the same text carries different labels, so the right label can't be determined. Example: "Why did the price go up in October?" is labeled both shipping and billing. I dropped every row in these groups. If you'd rather keep one per group, those rows are in `removed.csv`.
- **Missing label (7)**
- **Empty or whitespace-only text (6)**
- **Exact duplicates (8):** identical except for ticket_id, with the same date, channel, text, label, and minutes. The later copy is removed and the reason names the earlier ticket.

**Fixed in kept rows:**
- **Labels (13):** normalized to lowercase and merged typos and variants: `Login`/`log in`/`login ` to `login`, `bugs`/`Bug`/`bug ` to `bug`, `biling`/`BILLING`/`Billing`/`billing ` to `billing`, `shiping`/`SHIPPING`/`Shipping` to `shipping`.
- **Dates (9):** `DD/MM/YYYY` converted to ISO `YYYY-MM-DD`. I read these as day-first, which fits every value in the file.
- **minutes_to_close (4):** the negative values (-15, -3) and the 99999 placeholder are now blank. The rows themselves are kept because the label and text are valid.

**Left alone:** the Spanish ticket (T0017) and the German ticket (T0083) are kept, so the classifier will see some non-English text. Free text is otherwise unchanged, including the typo "The the calendar page stays white" (T0029, T0241 is removed as a duplicate of it).