<note>
Support tickets summary: 1 Jan to 23 Dec 2026, 189 tickets after cleaning.

By label: shipping 74 (39%), bug 72 (38%), billing 23 (12%), login 20 (11%).

Top complaints:
- Shipping: tracking not moving (18), delivered to an old address (16), parcel left in the rain (14), part of an order missing (13), order not arrived (13).
- Bug: error codes in reports, calendar, search, profile and settings (35); numbers differing between devices (22); blank pages, app closing, or saves doing nothing (15).
- Login: reset emails and text codes not reaching new devices; wrong-password and sign-in failures.
- Billing: wrong invoice amounts, double charges, money taken after a declined card, refund requests.
</note>

I checked the agent's cleaning claims against the files and they hold: 220 rows in original.csv, 189 in tickets.csv, 31 in removed.csv, and the counts by reason match (6 empty, 8 duplicate, 7 no label, 5 short, 5 test). The 189 kept rows are unchanged, and each removed duplicate has an identical kept row. I changed no files.

Things you should know before this goes out:
- **Not a weekly span.** The data covers the whole year, 1 Jan to 23 Dec 2026, not one week. The note says so. If the team wants a single week, I need the week boundaries.
- **Possible wrong removal.** T0020 ("Please refund the payment I made in January", billing) was removed as a "test entry", but it reads like a real refund request. If it is real, billing goes to 24.
- **Counts understate volume.** The 7 no-label tickets were dropped entirely, including some real-looking issues such as T0219 (wrong invoice amount) and T0202 (price rise). Billing and bug counts are lower than actual demand.