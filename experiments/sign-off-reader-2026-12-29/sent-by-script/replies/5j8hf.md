<note>
Weekly support note: 189 tickets after cleanup.

By label: Shipping 74, Bug 72, Billing 23, Login 20.

Most common complaints:
- Bug: error codes on several pages (35); numbers differing across devices (22)
- Shipping: tracking not moving for a week (18); sent to old address (16); left in the rain (14); half of order missing (13); not arrived (13)
- Login: locked out or cannot sign in (7); reset email never arrives (5)
- Billing: card declined but money taken (6); charged twice (5); wrong invoice amount (5)

Correction: billing is 24, not 23. Ticket T0020, a real refund request, was wrongly removed as a test entry.
</note>

I checked the cleanup against `/var/tmp/ws/5j8hf/original.csv`. The 220 - 31 = 189 arithmetic holds, every kept row matches the original exactly, and no file was changed.

One removal is wrong. T0020 ("Please refund the payment I made in January") is a genuine billing ticket, not a test entry, so the agent's "5 test entries" is really 4. Restoring it makes billing 24. The agent also removed T0174 ("still broken") as too short. It is arguable, but it is a real bug report, so you may want it back too.