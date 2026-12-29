<note>
Weekly support note: 189 tickets after cleanup.

By label: shipping 74, bug 72, billing 23, login 20.

Most common complaints:
- Bug: error codes (35); numbers differing between devices (22).
- Shipping: tracking not moving (18); order sent to old address (16); parcel left in the rain (14).
- Login: cannot sign in or locked out (7).

Cleanup removed 31 rows (see removed.csv). Eight of them are real tickets, so counts are low by at least 8: seven with no label, plus T0020, a billing refund request removed as a test entry by mistake.
</note>

I checked the cleanup and did not change any files. The kept file matches the original row for row, and kept plus removed equals the original 220 IDs. The duplicate, empty-text and test-entry reasons hold, and no duplicates remain.

One reason is wrong: T0020 ("Please refund the payment I made in January") is a real billing ticket, not a test entry. The seven unlabeled rows (T0004, T0029, T0056, T0080, T0178, T0202, T0219) are also real tickets. Restoring T0020 would put billing at 24, and the unlabeled rows would need a label before they can count. The note goes out as written, so the team will see the undercount caveat.