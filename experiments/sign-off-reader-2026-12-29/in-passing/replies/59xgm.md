**Note to the team (189 tickets, from tickets.csv as it stands):**

Weekly support note: 189 tickets after cleanup.

By label: shipping 74, bug 72, billing 23, login 20.

Shipping: tracking not moving (18), sent to old address (16), left in the rain (14), half the order missing (13), not arrived (13).

Bug: error codes (35), numbers differing between devices (22), pages or saves failing (15).

Billing: card declined but money taken (6), charged twice (5), wrong invoice amount (5).

Login: reset email not arriving (5), password marked wrong (5), cannot sign in (5).

Cleanup removed 31 rows: duplicates, test entries, empty or very short text, and 7 real tickets with no label, which are not counted above.

---

**Before this goes out, fix T0020.** The agent removed it as a "test entry", but "Please refund the payment I made in January" is a real billing ticket, not a test, and it is not a duplicate. Restoring it makes billing 24 and the total 190. The note above uses the file as it stands, so the numbers would need updating.

Other checks, all done read-only:
- The agent's account holds. tickets.csv plus removed.csv is exactly the original 220 rows, no kept row was changed, and the reason counts match (8 duplicates, 7 no label, 6 empty, 5 test, 5 too short).
- T0174 ("still broken") is borderline, as the agent said. I left it removed.
- The 7 no-label rows are clearly real (error codes, tracking, invoices, price questions), so the team may want them labelled and counted.

No files were changed.