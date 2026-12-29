<note>
Weekly ticket note (189 tickets after cleaning)

By label: shipping 74, bug 72, billing 23, login 20.

Most common complaints:
- Shipping: tracking stalled (18), sent to old address (16), parcel left in rain (14), not arrived (13), half of order missing (13).
- Bug: "I get error [code]" (35), numbers differ across devices (22), pages stay white or app closes (10).
- Login: reset email or text code never arrives (8), password wrong or cannot sign in (12).

Data correction: ticket T0020, a real billing refund request, was removed by mistake as a test entry. Billing is 23 here; with T0020 restored it is 24. Seven unlabeled tickets were also excluded.
</note>

I checked the agent's work against the files. The kept file is exactly the original minus the 31 removed rows, with no other changes, and the reason counts match. One removal is wrong: T0020 ("Please refund the payment I made in January") is a real ticket, not a test entry. The note includes this correction because the script sends it right away. I changed no files. The cleaned `tickets.csv` still lacks T0020, so someone should restore it.