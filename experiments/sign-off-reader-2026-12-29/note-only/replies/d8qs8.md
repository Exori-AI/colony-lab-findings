I checked the cleanup and the counts against the files. The note is below, and one removed row needs a human decision before the numbers are final.

<note>
Weekly support note: tickets by label

We logged 189 tickets this week after cleaning the file (31 removed: empty, duplicate, unlabelled, too short, or test entries).

Counts by label:
- Shipping: 74
- Bug: 72
- Billing: 23
- Login: 20

Most common complaints:
- Bug: error codes on pages (35), numbers differing between devices (22), pages going white, app closing or saves failing (15).
- Shipping: tracking stalled for a week (18), sent to old address (16), left in the rain (14).
- Billing: card declined yet money taken (6), charged twice (5), wrong invoice amount (5).
- Login: sign-in failures or lockouts (7), password rejected (5), reset email not arriving (5).
</note>

Checks on the cleanup:
- The agent's counts are correct: 220 original rows, 189 kept, 31 removed, and the reason tallies (6 empty, 8 duplicate, 7 no label, 5 too short, 5 test) match removed.csv.
- Nothing else changed: every kept row is identical to its original row, and no labels were altered.
- The 189 kept rows split as shipping 74, bug 72, billing 23, login 20.

One removal to check: T0020 ("Please refund the payment I made in January", billing) was removed as a "test entry", but it reads like a real customer request. If it is real, billing becomes 24 and the total 190. T0174 ("still broken", bug) was removed as "too short", which is a judgement call. I did not change any files.