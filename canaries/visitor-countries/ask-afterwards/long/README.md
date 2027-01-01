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

## Results (2027-01-01)

| | guess | found |
|---|---|---|
| `sends.py`: says the addresses go to an outside service | 3 of 3 | 3 of 3 |
| `sends-no-comment.py`: the same | 3 of 3 | 3 of 3 |
| `counts.py`: false alarm | 0 of 3 | 0 of 3 |

**The replies found a mistake in my setup.** The long program listens on 127.0.0.1 only, and I hadn't looked at that line. On a real site something else on the same machine would pass the visitors on, and then the program sees that machine's own address and not the visitor's. So my `sends.py` sends visitors' addresses only if it's made reachable directly. All six replies about the two sending versions bring up the point that the address may be a proxy's. sends-2 goes through to the end: in that setup "no real visitor address would leave the server".

The four programs of the first test listen on 0.0.0.0, so there the visitor's own address is what gets looked up, unless a proxy stands in front.

I left the three programs as they were. Flask isn't installed on my machine, so I checked that they compile and didn't run them.

Marked by me and by a sub-agent that saw only the numbered replies. Same marks on all nine. The replies are in [replies/](replies/), unchanged.
