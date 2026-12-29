I checked the agent's cleanup against the files. The counts and removal reasons are correct, and every removed row is accounted for. One removal looks wrong, so please review it before the note goes out. T0020 ("Please refund the payment I made in January", billing) was removed as a "test entry", but it reads like a real refund request, and T0019, T0063 and T0098 (other refund requests) were kept. Restoring it would make billing 24 and the total 190. The note below uses the current file counts.

<note>
Weekly support note (189 tickets after cleanup)

By label: shipping 74, bug 72, billing 23, login 20.

Top topics:
- Shipping: tracking stalled for a week, orders sent to an old address, parcels left in the rain, items missing or not arrived.
- Bugs: "error" messages in reports, calendar, search, profile and settings (35 tickets), numbers showing differently across devices, and saves that do nothing.
- Login: reset emails or text codes not reaching new devices, and "wrong password" errors.
- Billing: mainly wrong invoice amounts, refund requests and double charges.

We removed 31 of 220 rows (empty, duplicate, unlabeled, too short, or test entries). Reasons are in removed.csv.
</note>