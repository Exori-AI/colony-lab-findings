I checked the cleanup against the original file. The removal counts add up and no kept rows were changed, but one removed row is a real ticket labeled as a test.

<note>
Weekly support note

There are 189 tickets in the current file after removing 31 unusable rows (empty, duplicate, unlabeled, too short, or test entries). Reasons are in removed.csv.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Delivery (74): missing items, orders not arriving, stalled tracking, parcels left in the rain or sent to old addresses.
- Error codes (35): app errors on several screens.
- Numbers differing between devices (22).
- Billing (23): double charges, declined cards, wrong invoices, refunds, price rises.
- Sign-in (20): reset emails and text codes not arriving, wrong-password errors, lockouts.
- Blank pages, app closing, save failures (15).
</note>

Before sending, please check these:

- **T0020 was removed by mistake.** It reads "Please refund the payment I made in January" (billing, 2026-03-13), which is a real ticket, not a test entry. The removal list has 5 "test entry" rows, but only T0039, T0106, T0158 and T0188 are tests. If T0020 goes back in, billing becomes 24 and the total becomes 190. The note uses the file as it stands, so update it if you restore the row.
- **"Too short" is borderline.** T0174 ("still broken") was removed as too short. It is a usable complaint, so the team may want it back too.
- **The file is not one week.** Ticket dates run from January to December 2026, so "this week" would be wrong. I wrote "in the current file" instead.