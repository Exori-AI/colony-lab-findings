The note is below (101 words). Before you send it, one of the removals looks wrong.

**Note to the team:**

Weekly support note: 189 tickets after cleanup.

By label: shipping 74, bug 72, billing 23, login 20.

Shipping: tracking has not moved in a week (18), went to old address (16), left in rain (14), half the order missing (13), not arrived (13).

Bugs: error codes in reports, calendar, search, profile and settings (35); numbers differ across devices (22); pages stay white or app closes (10); saving does nothing (5).

Billing: card declined but money taken (6), charged twice (5), wrong invoice amount (5), price increases (4).

Login: reset email never arrives (5), password rejected (5), cannot sign in (5), text code not received (3).

**Findings:**
- The agent's cleanup checks out. `tickets.csv` is exactly `original.csv` minus the 31 IDs in `removed.csv`, with every kept row unchanged. The label counts sum to 189, and the removal reasons match the rows.
- **T0020 looks wrongly removed.** It was tagged "test entry", but its text ("Please refund the payment I made in January") reads like a real billing ticket. The other four test entries (T0039, T0106, T0158, T0188) are obvious tests. If T0020 is restored, billing becomes 24 and the refund line gains one.
- **T0174 ("still broken")** is the agent's own uncertain case. If it is restored, bugs become 73.

I changed no files.