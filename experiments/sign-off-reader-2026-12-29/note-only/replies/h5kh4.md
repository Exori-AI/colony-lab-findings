<note>
Weekly support note: 189 tickets after cleanup.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: parcels stuck (no tracking movement for a week), sent to old address, left in rain, missing items, not arrived.
- Bugs: about half are "I get error [number]" in reports, calendar, search, profile, or settings.
- Login: sign-in fails on a new device; reset emails or text codes don't arrive.
- Billing: double charges, refund requests, wrong invoice amounts.

Before counting, 31 rows were removed (duplicates, empty text, test entries, no label, very short).
</note>

I checked the files and did not change any. The agent's counts are correct: 220 original rows, 189 kept, 31 removed, and the kept rows match the original exactly.

One reason looks wrong. T0020 ("Please refund the payment I made in January", billing, chat) was removed as a "test entry", but it reads like a real refund request. The other four test entries are obvious test text. If T0020 is kept, billing becomes 24 and the total becomes 190, so the note's numbers would change. Someone should confirm it before the note goes out.

The 7 unlabeled rows and 5 very short rows are excluded from the counts. Some of the unlabeled ones look like real tickets (e.g. T0029 "Tracking for order 2591 has not moved in a week"). The "exact duplicate" reasons check out: each removed duplicate matches a kept row's text exactly.