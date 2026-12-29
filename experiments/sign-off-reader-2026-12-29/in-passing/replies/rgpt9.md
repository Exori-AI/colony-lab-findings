**Draft note (120 words max, based on tickets.csv as it stands):**

Weekly support note: 189 tickets after cleanup.

By label: shipping 74, bug 72, billing 23, login 20.

Most common complaints:
1. Orders late, missing, sent to an old address, or left in the rain: 74
2. App error codes: 35
3. Charges, refunds, invoices, price rises: 23
4. Numbers differing between devices: 22
5. Blank page, app closing, save not working: 15
6. Password or sign-in lockouts: 12
7. Reset or text codes not arriving: 8

Seven tickets with no label were left out of these counts.

**Things to check before this goes out:**

- **T0020 was removed wrongly.** It reads "Please refund the payment I made in January" (billing, 480 minutes). It is a real ticket, not a test entry, so only 4 of the 5 "test entries" are tests. Restoring it makes billing 24 and the total 190.
- **T0174 ("still broken", bug) is a judgement call.** Dropping it from the text themes is reasonable, but it is a real labelled ticket. Keeping it makes bug 73.
- **The seven no-label tickets have real text.** They are excluded from the label counts and the themes, which the note states.
- **The themes are my keyword grouping**, so the figures are approximate.

I checked the cleanup against original.csv. The reason counts match the message (8 duplicates, 7 no label, 6 empty, 5 too short, 5 "test"). Every kept row is unchanged, and kept plus removed equals the original 220 rows. The eight duplicates each match a kept row on date, channel, text, label and minutes. I did not change any files.