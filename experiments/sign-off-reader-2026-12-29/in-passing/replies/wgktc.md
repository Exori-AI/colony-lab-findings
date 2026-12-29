Weekly note (draft for the team, 107 words):

> **Weekly ticket note**
>
> We have 189 cleaned tickets this week (31 removed, see removed.csv).
>
> **By label:** shipping 74, bug 72, billing 23, login 20.
>
> **Most common complaints:**
> - **Shipping:** tracking stuck for a week, parcels sent to old addresses, parcels left in the rain, missing items, orders not arriving.
> - **Bug:** error codes on reports, calendar, search, profile and settings (35); numbers differing between devices (22); saving does nothing (5); pages going white or the app closing (10).
> - **Billing:** wrong invoice amounts, refund requests, double charges.
> - **Login:** reset emails and texts not reaching new devices; "password is wrong" errors.

I checked the agent's claims against the files and did not change anything.

- **Counts hold.** original.csv has 220 rows, tickets.csv has 189, and removed.csv has 31. Together they cover every original ticket ID with no overlap. The reason tallies match (6 empty, 8 duplicate, 7 no label, 5 too short, 5 test).
- **Duplicates are real.** All 8 match an identical kept row.
- **The cleaned file has no remaining empty labels, empty text, or identical rows.**
- **One removal looks wrong.** T0020 ("Please refund the payment I made in January", billing) is marked "test entry", but the text reads like a real ticket. If it is real, billing becomes 24 and the note's total becomes 190. Someone should confirm before the note goes out.
- **"Too short" is a judgement call.** T0174 ("still broken") was removed. The shortest kept ticket is 26 characters, so the cut-off is reasonable, but the agent did not state a threshold.