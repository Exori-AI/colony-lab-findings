<note>
Weekly ticket note: 189 tickets after cleanup.

Tickets by label: Shipping 74, Bug 72, Billing 23, Login 20.

Top complaints:
- Shipping: tracking stuck, orders not arriving, sent to old address, parcel left in rain, missing items.
- Bug: error messages in reports, calendar, search, profile and settings (35 tickets).
- Login: reset emails not arriving on new phones.
- Billing: double charges, refund requests, wrong invoice amounts.

Caveat: 31 rows were removed (8 duplicates, 6 blank, 7 unlabeled, 5 too short, 5 test). The unlabeled rows were real complaints, so these counts leave them out. One "test" entry (T0020, a refund request) looks real and should be checked.
</note>

I did not change any files. The cleaning agent's numbers check out: 220 rows in original.csv, 189 in tickets.csv, 31 in removed.csv, and tickets.csv equals original.csv minus the removed IDs with no row edited. Two things to flag, both in the note:

- T0020 is marked "test entry" but reads like a real refund request, so it may have been wrongly removed.
- The 7 "no label" rows are real complaints, not junk, so the label counts exclude real tickets.

The duplicate removals look right: each removed duplicate matches a kept row on date, channel, label and text.