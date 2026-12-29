<note>
Weekly support note: 189 tickets after cleanup (31 duplicate, blank, unlabelled, test or too-short rows removed). By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: tracking not moving (18), order sent to old address (16), parcel left in the rain (14), half the order missing (13), order not arrived (13).
- Bug: "I get error [code]" in reports, settings, profile, calendar or search (35); numbers differing between devices (22); app closing, saves doing nothing, or pages stuck blank (15).
- Login: sign-in failures (20): reset emails or text codes not arriving, "password is wrong", locked out after a phone change.
- Billing: double charges, declined cards still debited, refunds, wrong invoice amounts, price questions (23).
</note>

I checked the agent's work. The counts and label totals are right, and tickets.csv is exactly original.csv minus the 31 removed rows. No files were changed.

One removal looks wrong. T0020 is in removed.csv as a "test entry", but its text is a real refund request: "Please refund the payment I made in January" (billing, chat, 2026-03-13). The other four test entries (T0039, T0106, T0158, T0188) are clearly test text. If T0020 is a real ticket, the file should have 190 tickets and billing should be 24, so the note would need those two figures changed. I did not edit anything, so you will need to decide whether to restore it.

The theme counts come from keyword grouping of the ticket text, so treat them as close approximations.