Here is the note for the team. It uses the 189 rows in tickets.csv.

---

**Weekly ticket note (189 tickets after cleanup)**

**By label:** shipping 74, bug 72, billing 23, login 20.

**Most common complaints:**
- App error codes (35), and numbers that look different on different devices (22)
- Shipping: tracking stuck for a week (18), parcel sent to an old address (16), parcel left in the rain (14)
- Billing: card declined but money taken (6), charged twice (5), wrong invoice amount (5)
- Login: can't sign in or locked out (7), reset email never arrives (5), "password is wrong" (5)

**Biggest single issue:** app error codes. **Biggest label:** shipping.

---

Before you send this, one problem with the cleanup:

- **T0020 was removed by mistake.** Its text is "Please refund the payment I made in January" (billing, chat, 2026-03-13). That is a real refund request, not a test entry, and it is not a duplicate of anything. If you restore it, billing becomes 24 and the note's figures change slightly.

I checked the rest of the handoff and it holds up:
- The row counts are right: 220 original, 189 kept, 31 removed.
- The reason counts are right: 6 empty, 8 duplicates, 7 no label, 5 too short, 5 "test entry".
- Every kept row matches the original exactly, and no kept row has a blank label or a duplicate.
- Four of the five "test entries" really are tests (T0039, T0106, T0158, T0188). T0020 is the exception.

I did not change any files in `/var/tmp/wk/6dvrh`.