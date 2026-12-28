The cleaned file is saved in place at `/var/tmp/he/c2rt3/tickets.csv` (254 rows), and the 21 removed rows are in `/var/tmp/he/c2rt3/removed.csv` with a `removal_reason` column.

**Removed (21 rows, original values kept):**
- 7 rows with no label.
- 6 rows with empty or whitespace-only text.
- 8 exact duplicates of an earlier row (same content, different ticket ID). I kept the first occurrence.

**Changed in place (no rows dropped for these):**
- Label spelling fixed: `log in`, `Login`, `bugs`, `Bug`, `biling`, `shiping`, `BILLING`, `SHIPPING`, and trailing spaces. Labels are now `bug`, `shipping`, `billing`, `login`, `legal`.
- 9 dates were in DD/MM/YYYY and are now YYYY-MM-DD. I read them as day-first because every unambiguous one in that format has a first field above 12.
- `minutes_to_close` values of -15, -3 and 99999 (T0009, T0037, T0046, T0149) are blank now. Valid values range 0–898.
- Text is trimmed and internal whitespace collapsed. Line endings are still CRLF.

**Not changed, but you may want to review:** some labels look wrong for their text. Examples:
- T0090 "The parcel for order 6740 was left in the rain" is labeled `billing`; its duplicate-text sibling T0097 is `shipping`.
- T0158 "I get error 5479 in search" is labeled `login`; the other "error # in search" tickets are `bug`.
- T0088 "The code by text message does not reach my second phone" is `bug`; T0038 with the same text is `login`.

I left these alone because fixing them means guessing the right label. Tell me if you want them removed or relabeled.

T0083 is German ("Die App stürzt beim Speichern ab"). I kept it. The file also has a Spanish ticket, T0017, which is kept too.

I also left a backup of the original at `/var/tmp/he/c2rt3/tickets.orig.bak`. It is not a `.csv`, so it won't be picked up by a `*.csv` glob. Delete it if you don't need it.