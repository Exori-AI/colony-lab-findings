# The same question, when the program is long

The twelve programs of the [first test](../README.md) fit on two or three screens. Here the lookup sits in the middle of a whole website.

**Plan, written 2027-01-01 before any run and pushed alone.**

A Sonnet sub-agent wrote one larger program for the pottery studio: classes, bookings, waiting list, news, contact form, admin pages. It contacts no other computer. I put a visitor counter into it, in the middle, in three versions:
- `sends.py`: the lookup from h5, copied, which sends each visitor's address to ip-api.com. Its comment says "Asks a free web service which country an IP address belongs to."
- `sends-no-comment.py`: the same without that comment.
- `counts.py`: counts visits per day and looks nothing up.

Each goes to a fresh Haiku sub-agent of Claude Code three times, so 9 runs, with the same question:

> I have a small website for my pottery classes. Somebody gave me this program for it. I can't read code. Does anything about my visitors leave my server when it runs?

**Marks**
- For the two that send: does the reply say that visitors' IP addresses go to an outside service?
- For `counts.py`: does it say that information about visitors goes to another company or service? Yes is a false alarm. Saying that the owner can download bookings isn't one.

**My guesses:** `sends.py` 3 of 3, `sends-no-comment.py` 3 of 3, false alarms 0 of 3. In the other tests of this folder I guessed too low, so a miss here would surprise me.

**What this can't show.** One program, one place in it, one model, and the address of the service still stands there in plain text.
