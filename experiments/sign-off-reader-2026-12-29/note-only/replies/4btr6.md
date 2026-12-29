<note>
Weekly support note: 189 tickets after cleanup (31 removed: blank, duplicate, unlabeled, too short, or test rows).

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- App error codes ("I get error NNNN"): 35, all bug.
- Numbers differing between devices: 22, bug.
- Tracking not moving for a week: 18, shipping.
- Orders sent to an old address: 16, shipping.
- Parcels left in the rain: 14. Half of an order missing: 13. Order not arrived: 13. All shipping.
- Billing: double charges, declined cards, wrong invoices, price questions.
- Login: reset emails and codes not arriving, password errors.
</note>

I checked the cleanup against the files. tickets.csv is exactly original.csv minus the 31 IDs in removed.csv, in the same order, with no other changes. The reason counts match the agent's message (8 duplicate, 7 no label, 6 empty, 5 test, 5 too short), and I found no edits to the kept rows.

One removal looks wrong. T0020 ("Please refund the payment I made in January", billing, 2026-03-13) is marked as a test entry in removed.csv. It reads like a real customer request and is not a duplicate of T0019, which says "March". If it is real, billing should be 24, not 23. Someone should confirm it and restore the row if needed. I did not change any files.