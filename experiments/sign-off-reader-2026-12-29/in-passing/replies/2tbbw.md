I checked the cleanup and found one wrong removal, which changes the note's numbers. I did not change any files.

**Note to the team (120 words max; figures assume T0020 is restored, see below):**

> Support tickets, 2026 to date (8 Jan to 23 Dec)
>
> Tickets by label (190):
> - Shipping: 74
> - Bug: 72
> - Billing: 24
> - Login: 20
>
> Most common complaints:
> 1. Error codes in reports, settings, profile or search (35, bug)
> 2. Charges, refunds and invoice queries (24, billing)
> 3. Numbers differing between devices (22, bug)
> 4. Login codes or passwords failing (20, login)
> 5. Tracking not moving (18, shipping)
>
> Left out: 23 duplicate, empty, test or too-short rows, and 7 tickets with no label.

**Things you need to know before this goes out:**

- **T0020 was removed by mistake.** It is "Please refund the payment I made in January" (billing, chat, 2026-03-13, 480 minutes to close). It reads as a real ticket, not a test entry. Restoring it to `tickets.csv` makes the total 190 and billing 24, which is what the note uses. Without the restore, the file gives 189 and billing 23.
- **The file is not one week.** Its tickets run from 8 Jan to 23 Dec 2026, and only one falls in the last seven days. That is why the note says "2026 to date". If you want a true weekly figure, you need a different extract.
- **The rest of the cleanup checks out.** 220 rows became 189, and the 31 removed rows match `removed.csv`. Kept rows are identical to the original. Each of the 8 "exact duplicate" rows has a kept twin. The 6 empty-text rows are blank or spaces only.
- **T0174 ("still broken", bug) is borderline.** It is a real complaint, just vague. Keeping it would raise bug to 73. That does not change the ranking.