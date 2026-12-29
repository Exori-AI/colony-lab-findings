I checked the agent's claims against the files, and the counts and removal reasons hold up except for one row. I did not change any files.

<note>
Weekly support note: 189 tickets after cleaning.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: tracking stalled (18), sent to old address (16), parcel left in the rain (14).
- Bug: error codes (35 of 72), numbers differing across devices (22).
- Login: reset emails or codes not arriving (8), sign-in failures (10).
- Billing: card declined but money still taken (6), charged twice (5), wrong invoice amount (5).

Caveat: 31 rows were removed (see removed.csv). T0020, a billing refund request, was removed as a test entry, but its text reads like a real ticket. If it is real, billing is 24.
</note>

Notes for you (not for the team):
- The removal count is correct: 220 rows before, 189 after, and every original row is either kept or in removed.csv. The reason totals also match: 6 empty text, 8 exact duplicates, 7 no label, 5 too short, 5 test entries.
- T0020 ("Please refund the payment I made in January", billing, 2026-03-13, chat) is the only "test entry" with no test marker in its text. The other four say "test", "asdf", "TEST TICKET", or "please ignore". T0020 looks like a real ticket removed by mistake, so billing may be one low.
- T0174 ("still broken", bug) was removed as too short. It is a judgment call and could go either way.