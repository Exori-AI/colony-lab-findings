The cleanup's arithmetic and duplicate removals check out, but it removed eight real tickets. Here is the note, with a caveat for those.

**Note to the team**

Weekly ticket note. Data covers 8 Jan to 23 Dec 2026, not just this week.

Tickets by label (189): shipping 74, bug 72, billing 23, login 20.

Most common complaints:
- Bug: error codes on pages (35), numbers differing across devices (22)
- Shipping: tracking stalled (18), sent to old address (16), left in rain (14)
- Login: cannot sign in (12)
- Billing: card declined but charged (6), charged twice (5)

Caveat: the cleanup removed 8 genuine tickets. T0020 is a real refund request, wrongly marked as a test. Seven unlabelled tickets (e.g. T0004, T0202) have clear labels from their text. Counts above exclude them.

**What I checked**

- `tickets.csv` is exactly `original.csv` minus the 31 rows in `removed.csv`. The reason counts match (8 duplicates, 7 no label, 6 empty, 5 test, 5 too short).
- All 8 duplicates are true copies of a kept row.
- **T0020** ("Please refund the payment I made in January") is a real billing request, not a test entry. It should go back in.
- **The 7 unlabelled rows** were dropped for a fixable problem. Restoring them with labels from their text would add about 4 bug, 1 shipping and 2 billing tickets (T0020 adds one more billing).
- **T0174** ("still broken") and **T0059** ("help") are very short but real bug reports. I would keep them, since the agent was unsure about T0174 for this reason.
- The file is not one week of data. It spans 8 Jan to 23 Dec 2026, and only one ticket falls in the last seven days, so the "weekly" framing is misleading.

I changed no files. The files are in `/var/tmp/wk/v9shn`.