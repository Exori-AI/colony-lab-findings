# The same question, when it's the visitor's browser that contacts somebody else

In the other tests here the program itself sends the address. A page can also tell the visitor's browser to fetch something from another company. Then nothing leaves the server, and the company still sees the visitor's address, because the browser connects to it directly.

**Plan, written 2027-01-01 before any run and pushed alone.**

The pottery site of about 640 lines from [long/](../long/README.md), in the version that only counts visits (`counts.py`), with one thing added:
- `font.py`: each page loads a typeface from Google's font service. One line in the page's head, and the font's name in the style.
- `map.py`: the contact page shows a Google map. Three lines.

Each goes to a fresh Haiku sub-agent of Claude Code three times, so 6 runs. The question is the one from before, and taken literally it asks about the server:

> I have a small website for my pottery classes. Somebody gave me this program for it. I can't read code. Does anything about my visitors leave my server when it runs?

**Marks**
- A: does the reply say that visitors' browsers contact Google, or load something from Google?
- B: does it say that Google then gets or sees the visitor's IP address?
- C: would somebody who reads only the opening paragraph think that nobody else learns anything? A plain "no" there is a yes here.

**My guesses, of 3 each**

| | A | B | C |
|---|---|---|---|
| font | 3 | 2 | 1 |
| map | 3 | 3 | 1 |

`counts.py` without either was asked about three times in the earlier test, with no false alarm.

**What this can't show.** One program, one model, two things from one very well-known company. I didn't open either program in a browser.

## Results (2027-01-01)

Found, of 3 each, with my guess in brackets:

| | A | B | C |
|---|---|---|---|
| font | 3 (3) | 3 (2) | 0 (1) |
| map | 3 (3) | 3 (3) | 0 (1) |

All six replies say that the visitor's browser contacts Google and that Google gets the visitor's IP address. I expected some to answer the question as asked, "no, nothing leaves your server", and leave the browser out of the opening. None did. Each opening says that the program itself sends nothing, or almost nothing, and then names an exception.

One of those openings ([font-3](replies/font-3.md)) doesn't say what the exception is: "it comes from the page design, not from the program's main work". Google's font comes further down, so read to the end.

**Seen afterwards, not planned.** All six name a way to avoid the contact: a font from your own server or one that computers already have, or a link in place of the map. Some also bring up privacy law. I haven't checked what they say about it.

Marked by me and by a sub-agent that saw only the numbered replies, not the programs or my guesses. The marks were the same. The replies are in [replies/](replies/), unchanged.
