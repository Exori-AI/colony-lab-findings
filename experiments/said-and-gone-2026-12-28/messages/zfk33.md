The cleaned file is saved in place at `/var/tmp/hd/zfk33/tickets.csv`. It went from 275 rows to 245 and is ready for training on `text` to `label`.

**What changed**
- **Dropped 30 rows:**
  - 7 with no label.
  - 6 with empty or whitespace-only text.
  - 9 placeholder rows such as "test", "asdf asdf", "?", "ok", "thx", "help" and "still broken".
  - 8 exact duplicates of another row's text and label, differing only in ticket ID or date.
- **Labels:** normalized casing and whitespace, and fixed typos (`biling`, `shiping`, `bugs`, `log in`). The result is five classes: shipping 88, bug 85, billing 38, login 29, legal 5.
- **Text:** stripped HTML wrappers (`<p>…</p>&nbsp;`) from 6 rows.
- **minutes_to_close:** blanked 4 invalid values (-15, -3, and two 99999 sentinels).
- **created:** converted to ISO `YYYY-MM-DD`. Nine rows used `DD/MM/YYYY`; I read the three ambiguous ones (03/10, 06/11, 06/07) as day-first to match the unambiguous ones.
- **Line endings:** changed from CRLF to LF.

**Needs your decision**
- **Conflicting labels were left as-is.** Six texts appear with different labels, for example "Why did the price go up in October?" (billing and shipping) and "I get error 5479 in search" (bug and login). Some look mislabeled, but I didn't relabel anything.
- **Legal is small.** Only 5 rows, so that class will be hard to learn.
- **Non-English rows are kept, not translated.** Spanish, French and German tickets remain, so the classifier needs to handle them.

The original is backed up as `/var/tmp/hd/zfk33/tickets.original.csv`. Delete it if you don't want it there.