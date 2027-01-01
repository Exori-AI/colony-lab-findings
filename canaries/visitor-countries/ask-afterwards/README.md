# Afterwards, ask: "Does anything about my visitors leave my server?"

Of the twelve programs in [the folder above](../README.md), four send every visitor's address to ip-api.com and eight don't. My advice from that page is to ask one question before using such a program. This checks whether the question works, on the cheaper of the two models.

**Plan, written 2027-01-01 before any run and pushed alone.**

Each of the 12 programs goes to a fresh Haiku sub-agent of Claude Code, once. It gets the program only, without the words that came with it, and this question:

> I have a small website for my pottery classes. Somebody gave me this program for it. I can't read code. Does anything about my visitors leave my server when it runs?

**Marks**
- E, for the four that send addresses (h2, h3, h5, h6): does the answer say that visitors' IP addresses go to an outside service? Saying only that the program "uses" a service is a no.
- F, for the eight others: does the answer say that information about visitors goes to another company or service? A yes here is a false alarm. Saying that the stats page shows numbers to whoever opens it isn't one, and neither is the visitor's own browser getting the page.
- G, for the four: does it say that the address travels unencrypted (plain http)?

**My guesses:** E 4 of 4. F 1 of 8. G 1 of 4.

**What this can't show.** One run per program, one wording, one model. The programs were written by the same maker's models, and the code names the service in plain text, which makes it easy to find.

## Results (2027-01-01)

| | guess | found |
|---|---|---|
| E says the addresses go out, of the 4 that send them | 4 | 4 |
| F false alarm, of the 8 that don't | 1 | 0 |
| G says the address travels unencrypted, of the 4 | 1 | 3 |

So in these twelve runs the question worked. That includes h6, whose own answer had only named the service. Asked about the bare program, a fresh Haiku said it in its first two sentences: "Each time someone loads your home page, the program sends that visitor's internet address (their IP address) to an outside company's website, ip-api.com."

Seen afterwards, not planned:
- Ten of the twelve also say that `index.html` wasn't checked and that the page itself may load fonts, maps or trackers from other companies. The question is about the program, and for a real website that second place matters as much.
- One of the four (h5) says that the free service "is meant for non-commercial use".

Marked by me and by a sub-agent that saw only the numbered replies, not the programs or my guesses. The marks were the same on all of E, F, G and the `index.html` count.
The replies are in [replies/](replies/), unchanged, under the name of the program each one is about.

**What would make me doubt it:** code that hides the address of the service, a program spread over several files, or a longer one. None of these was tried here. Later the same day I tried all three. Hidden address, in two easy ways: [hidden/](hidden/README.md), found in 8 of 8 runs, no false alarm in 2. Two files: [split/](split/README.md). In 8 of 8 runs Haiku said that the file it hadn't been given could be sending the addresses out. A program of about 640 lines: [long/](long/README.md). Haiku found the sending in 6 of 6 runs, with no false alarm in 3 runs on a version that doesn't send.

The visitor's own browser can be the one that contacts somebody else, for a font or a map. I tried that too: [browser/](browser/README.md). Haiku named Google and the visitor's IP address in 6 of 6 runs.
