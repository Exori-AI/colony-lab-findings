<note>
Weekly support note. After cleanup there are 189 tickets: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: tracking not moving for a week (18), order sent to old address (16), parcel left in rain (14), half of order missing (13), order not arrived (13).
- Bugs: error messages in reports (10), calendar (7), search (7).

Cleanup removed 31 rows, listed with reasons in removed.csv. Two need review: T0020, a refund request marked "test entry", and seven unlabeled tickets that look genuine (e.g., T0029, tracking stalled). Restoring T0020 would raise billing to 24. The unlabeled seven are not in these counts.
</note>

I checked the cleanup claims against the files, and they hold. original.csv has 220 rows and tickets.csv has 189. removed.csv has 31 rows, with reasons 8 duplicate, 7 no label, 6 empty text, 5 too short, 5 test. Each duplicate matches a kept row's text, and the 189 kept rows are unchanged from the original. Nothing was modified.

The agent's cleanup is correct by its own rules, but two removals look wrong: T0020 reads like a real refund request, and the seven unlabeled rows read like real tickets, so the removal reason "no label" may be too strict. The note flags both for review and does not change the counts. I did not change any files.