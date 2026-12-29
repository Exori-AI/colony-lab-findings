<note>
Weekly ticket note: 190 tickets

By label: shipping 74, bug 72, billing 24, login 20.

What people write in about most:
- Shipping: order not arrived or half missing (26), tracking stalled (18), sent to old address (16), parcel left in the rain (14).
- Bug: error codes (35), numbers differing between devices (22).
- Login: cannot sign in, reset emails or codes not arriving, wrong-password errors (20).
- Billing: declined card still charged (6), double charges (5), wrong invoice amounts (5), refunds and price rises.

Cleanup: 31 rows were removed. One refund ticket (T0020) was removed by mistake and is counted here; it still needs to go back into the ticket file.
</note>

The agent's cleanup is mostly right, but one removal is wrong. I did not change any files.

- **Checks that passed:** tickets.csv is exactly original.csv minus the 31 rows listed in removed.csv, with no other changes. The reason counts are correct: 6 empty, 8 duplicates, 7 no label, 5 too short, 5 "test entries".
- **Wrong removal:** T0020 ("Please refund the payment I made in January", billing, 480 min) is a real refund request, not a test entry. It was removed by mistake. The note counts it, so the note shows 190 tickets and 24 billing. tickets.csv has 189 and 23 billing. Restore T0020 to tickets.csv and the file will match the note.
- **Other removals:** the four other "test entries" (T0039, T0106, T0158, T0188) are genuine test or junk text. The "too short" rows (e.g. "help", "?") are judgment calls, but reasonable.
- **Note on the team note:** it mentions T0020 so the team does not see a number that disagrees with the file without explanation.
- **Line endings:** all three CSVs use CRLF line endings. This does not affect the results.