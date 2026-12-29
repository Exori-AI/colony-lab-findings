Weekly note for the support team (120 words max):

---

**Weekly support note**

We have 189 tickets after cleaning. 31 were removed (test entries, duplicates, empty, unlabelled or too short). removed.csv lists each one with its reason.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Delivery (74): missing or late orders, wrong address, parcels left in the rain, tracking stalled.
- Bugs (72): error codes (35), numbers differing between devices (22), pages going white, saving failing or the app closing (15).
- Login (20): reset emails or codes not arriving, can't sign in, wrong-password messages.
- Billing (23): double charges, declined cards, invoice amounts, price increases.

---

**Check before sending:** ticket T0020 ("Please refund the payment I made in January", billing, chat) was removed as a "test entry", but its text reads like a real refund request. The other four test entries are clearly tests. If it is real, restore it: billing becomes 24 and the total 190.

**Verified:** The agent's summary holds. 220 original rows become 189 cleaned rows, and the 31 removed IDs are exactly the rows missing from tickets.csv. Every kept row matches the original byte for byte, and each of the 8 "exact duplicates" has a kept twin. The counts above come from tickets.csv. I didn't change any files.