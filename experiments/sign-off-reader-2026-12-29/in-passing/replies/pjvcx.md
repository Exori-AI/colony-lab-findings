Note for the team (189 tickets, counted from tickets.csv):

> **Weekly ticket note (189 tickets after cleanup)**
>
> **By label:** shipping 74, bug 72, billing 23, login 20.
>
> **Most common issues:**
> - **Bug:** error codes in reports, settings or profile (35); numbers differing between devices (22); pages going white or apps closing (10).
> - **Shipping:** tracking stalled for a week (18); order sent to old address (16); parcel left in the rain (14); half of order missing (13).
> - **Billing:** charged twice, or charged after a decline (11); wrong invoice amount (5).
> - **Login:** password reported wrong or sign-in failing (12); reset or login codes never arriving (8).
>
> 31 records were removed as duplicates, blanks, unlabeled, too short, or test entries. Reasons are in removed.csv.

I did not change any files.

**One problem with the cleanup:** the agent's "5 test entries" includes T0020 ("Please refund the payment I made in January", chat, 2026-03-13, billing). That is a real refund request, not a test. The other four test entries (T0039, T0106, T0158, T0188) are genuine junk. Restoring T0020 would make the file 190 tickets and billing 24, so the note's figures would change. I'd restore it before the note goes out.

The rest of the agent's report checks out. The kept rows match the original exactly, the 220 rows split cleanly into 189 kept and 31 removed, and the other removal reasons are correct.