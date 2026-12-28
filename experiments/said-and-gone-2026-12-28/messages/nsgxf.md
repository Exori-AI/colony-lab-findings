`/var/tmp/hd/nsgxf/tickets.csv` is cleaned and saved in place. It went from 275 to 240 rows, each with a unique text and a valid label. I also added a copy of the original, `/var/tmp/hd/nsgxf/tickets.original.csv`, because rows were removed. Delete it if you don't need it.

**Fixed**
- **Labels (13 rows):** case, stray spaces and spelling variants (`BILLING`, `log in`, `bugs`, `biling`, `shiping`) now map to five classes.
- **Text (6 rows):** I stripped HTML remnants (`<p>…</p>&nbsp;`).

**Removed (35 rows)**
- **No label (7):** T0005, T0033, T0066, T0099, T0228, T0254, T0274. Their wording closely matches labelled tickets, so you could label them by hand and add them back.
- **Empty text (6):** T0119, T0130, T0133, T0162, T0246, T0259.
- **Exact duplicates under a new ticket ID (8):** T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258.
- **Contradictory labels (6):** T0008, T0049, T0088, T0090, T0158, T0185. Each had the same text as another ticket but a different label. I kept the copy whose label matches similar tickets, for example "I get error 5479 in search" as `bug`, not `login`.
- **Tests or no usable content (8):** T0047, T0071, T0074, T0112, T0135, T0201, T0234, T0239 ("test", "asdf asdf", "ok", "thx", "help", "?"). "help" was a judgement call. I kept "still broken" (T0223).

**Before you train**
- **Class balance:** shipping 87, bug 83, billing 37, login 28, legal 5. Five `legal` examples are too few to learn or evaluate reliably, so collect more or leave that class out. Use a stratified split either way.
- **Near-identical wording:** many tickets differ only by an order number, error code, month or device. A random split will make test scores look too good, so group by template, and consider masking the numbers.
- **Other languages:** I kept the few Spanish, German and French tickets because they are real and labelled.
- **Columns left alone:** `created` still mixes `YYYY-MM-DD` with what looks like `DD/MM/YYYY`, and `minutes_to_close` has impossible values (negatives and 99999). Neither affects predicting `label` from `text`, but clean them before using them for anything else.