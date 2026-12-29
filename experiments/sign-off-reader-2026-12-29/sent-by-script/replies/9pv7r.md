<note>
Weekly support tickets: 190 (includes T0020, see data note).
By label: shipping 74, bug 72, billing 24, login 20.

Top complaints:
- Shipping: tracking stalled for a week (18), sent to old address (16), parcel left in rain (14), not arrived (13), half the order missing (13).
- Bug: error codes on a page (35), numbers differ between devices (22), pages stay white (5), app closes (5), save does nothing (5).

Data note: T0020, a real billing refund request, was wrongly removed in cleanup as a test entry. It is counted here.
</note>

I checked the cleanup against the original file. The totals are right: 220 rows in, 31 removed, 189 kept, and the kept rows are identical to the original. The reason counts also match (6 empty, 8 duplicate, 7 no label, 5 too short, 5 test).

One removal is wrong. T0020 ("Please refund the payment I made in January", billing, 480 minutes) is a real ticket, not a test entry. Restoring it makes billing 24 and the total 190, so the note uses those figures. The cleaned file still has 189 rows. T0174 ("still broken") is also borderline for "too short", but I left it as removed. I changed no files.