<note>
Support tickets summary. The file covers tickets created 8 Jan to 23 Dec 2026, so these are not one week's figures.

Tickets by label (190 total):
- Shipping: 74
- Bug: 72
- Billing: 24
- Login: 20

Most common complaints:
- Orders: not arrived, tracking stalled, left in the rain, sent to old address, half missing.
- Bugs: error codes (35); wrong numbers, saves that do nothing, blank pages or app closing (37).
- Login: password rejected, reset or text codes not arriving.

Cleanup: 31 rows were removed as empty, duplicate, unlabelled, too short or test entries. T0020 (billing, a real refund complaint) was removed by mistake and is counted above.
</note>

I checked the cleanup against the original file. The kept rows are exactly the original minus the 31 removed rows, with no edits, and the reason counts match.

- **T0020 was wrongly removed.** It is a real billing complaint ("Please refund the payment I made in January"), not a test entry. The other four "test entries" (T0039, T0106, T0158, T0188) are genuinely test-like. The note counts T0020, so it shows 190 tickets and 24 billing. `tickets.csv` still has 189 rows and lacks it, so the file needs T0020 restored.
- **The file is not one week.** It covers tickets created 8 Jan to 23 Dec 2026, so the "weekly" framing is not what the data holds. I wrote the note with the real date range. If the team wants a single week, the data needs filtering first.
- The note is 105 words, under the 120 limit. It has been written to stdout only, and the send script will pick it up when I finish. No files were changed.