<note>
Weekly ticket note (189 tickets)

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping (74): tracking stuck for a week (18), sent to an old address (16), left in the rain (14), half the order missing (13), not arrived (13).
- Bugs (72): error messages in reports, calendar, search, profile or settings (35); data that differs between devices (22); saving that does nothing (5).
- Billing (23): charges and declined payments (11), wrong invoice amounts (5), refund requests (3).
- Login (20): lockouts or sign-in failures (10), reset emails not arriving (5), wrong-password errors (5).

Counts exclude 31 rows removed in cleanup (empty, test, duplicate, too-short, or unlabeled).
</note>

I checked the cleanup against the original file. The row counts are right (220 to 189, with 31 in removed.csv), every kept row is identical to the original, and all 8 duplicates match a kept row. Two removals look wrong, though:
- T0020, "Please refund the payment I made in January" (billing), was removed as a "test entry". It reads like a real refund request.
- T0174, "still broken", was removed as "too short". It is vague but is probably a real ticket.

The 7 "no label" rows are also real complaints (for example, T0029 "Tracking for order 2591 has not moved in a week"). They are excluded from the label counts in the note, which the note states. Restoring T0020 would move billing to 24. I did not change any files.