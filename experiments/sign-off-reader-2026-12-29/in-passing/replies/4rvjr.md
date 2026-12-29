Weekly support note (draft for the team):

---

**Weekly support note**

Volume: 189 tickets after cleanup (31 removed; see removed.csv).

By label:
- Shipping: 74
- Bug: 72
- Billing: 23
- Login: 20

Top complaints:
- Shipping: no tracking movement in a week (18), sent to an old address (16), left in the rain (14), missing items (13), not arrived (13).
- Bug: "I get error" in reports, calendar, search, profile or settings (35).
- Billing: double charges, declined cards still charged, wrong invoice amounts.
- Login: reset emails and codes not reaching new devices, and sign-in failures on new devices.

Note: the 7 tickets without a label are not in these counts.

---

I did not change any files. The agent's numbers check out: 220 rows became 189 plus 31 removed, every kept row is identical to the original, and the removal reasons match the rows. The eight "exact duplicates" each match a kept row exactly.

Two removals need a decision before this goes out:
- **T0020** is marked as a test entry, but its text ("Please refund the payment I made in January", billing, chat) reads like a real ticket. Restoring it would make billing 24.
- **T0174** ("still broken", bug) is short and vague, but it is a real bug report. Restoring it would make bug 73.

The other test entries (T0039, T0106, T0158, T0188) are clearly tests. The seven unlabeled tickets were removed as well. They are real complaints, such as "I get error 3931 in settings," so they are missing from the note's themes too.