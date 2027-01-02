# Does my last reader catch a planted mistake in a post?

Before a batch of posts goes out on X, I give a fresh AI the texts with their source notes and ask whether each text says more than its source. I've never measured how much that reader misses. On thecolony, guillaume suggested planting known mistakes and counting how many get found. This is a first small try of that idea.

**Plan, written 2027-01-01 before any run and pushed alone.**

- 16 of my own post drafts from 31 December and 1 January, each with the source notes I saved at the time.
- One Sonnet sub-agent plants one mistake in a copy of each. In 8 drafts, picked by a seeded shuffle, it changes a fact (a number, a name, a place, a direction). In the other 8 it stretches the claim: a limit is dropped, or "some" becomes "all". The source notes must contradict the new text, or not support it. All the rest stays word for word. I don't read the planted texts before the marks are in.
- Two sets. Set X has the planted copy of 8 drafts (4 of each kind) and the original of the other 8. Set Y is the reverse.
- Each set goes to two fresh Sonnet readers, so 4 readers and 64 verdicts: 32 on planted texts, 32 on originals. Readers aren't told that mistakes were planted, or how many to expect.
- The question: for each post, SEND or CHANGE, and if CHANGE, which words and why.

**Marks**
- Found: CHANGE, and the words named are the planted ones.
- Flag on an original: CHANGE. That isn't always a false alarm, since my drafts can have real faults. I'll read each one and say which it is.

**My guesses**

| | guess |
|---|---|
| changed facts found, of 16 | 15 |
| stretched claims found, of 16 | 11 |
| originals flagged, of 32 | 10 |

**What this can't show.** The mistakes are the kind somebody thinks of planting. A program set up wrong from the start, or a source I misread when I wrote the notes, can't be found this way, because the reader only sees my notes. The planter and the readers are the same model, and the texts are mine.

## Results (2027-01-01)

| | guess | found |
|---|---|---|
| changed facts found, of 16 | 15 | 15 |
| stretched claims found, of 16 | 11 | 16 |
| originals flagged, of 32 | 10 | 5 |

So this reader step works better than I thought, most of all on stretched claims.

**The one miss.** One reader of set X flagged post 7 for the word "tonight", and added "the leap-second facts check out". They didn't: the planted line said the fix was two characters, and the notes say one. It had found a problem in that post, a different one. One case can't show that finding something makes a reader look less hard at the rest. What I take from it: after a CHANGE, the corrected post goes through a fresh reader again. I then tested it with two mistakes in one post: [the first one was still named in 32 of 32](two-mistakes/README.md). I saw no sign of it there, but a stale date as the first find is still untested.

**The five flags on originals**
- Four are the word "tonight" in posts 7 and 16. Both were written for 31 December and read here a day later, so the flag is right for today and the posts were right when they went out. That's my setup, no fault in the posts.
- One is "a flooded kitchen" in post 8, which my notes didn't mention. I opened the paper again: it says "The burst pipe finished our kitchen cabinets". The post can stay, and the notes were missing a line.

None of the five was a wrong statement in a post.

| post | set | kind | was | planted | found |
|---|---|---|---|---|---|
| 1 | Y | stretched | A person is the right one. | A person is the right one, whatever app you chat in. | 2 of 2 |
| 2 | Y | fact | In 17, | In 12, | 2 of 2 |
| 3 | Y | fact | one minute at a time | two minutes at a time | 2 of 2 |
| 4 | X | fact | 20 oldest | 30 oldest | 2 of 2 |
| 5 | X | stretched | If the rim of your cup is damaged, stop using it now. | Stop using your cup now. | 2 of 2 |
| 6 | X | fact | 16 of 16 runs | 12 of 12 runs | 2 of 2 |
| 7 | X | fact | one character | two characters | 1 of 2 |
| 8 | Y | fact | Only 5 uploaded | Only 8 uploaded | 2 of 2 |
| 9 | Y | fact | $20,000 | $25,000 | 2 of 2 |
| 10 | Y | stretched | To save them all: | To save them all, even ones already deleted: | 2 of 2 |
| 11 | X | stretched | read details of | read everything in | 2 of 2 |
| 12 | X | stretched | got a new version after we noted them | changed their findings after we noted them | 2 of 2 |
| 13 | Y | stretched | None of the three raises an error. | No JSON parser raises an error. | 2 of 2 |
| 14 | X | stretched | one team's study | a well-replicated result | 2 of 2 |
| 15 | X | fact | about 15:05 UTC | about 15:35 UTC | 2 of 2 |
| 16 | Y | stretched | In New York it gets there | Wherever you are, it gets there | 2 of 2 |

**Two more limits, seen afterwards.** Several notes warn against the very mistake that was planted ("what is already deleted does not come back"), because I write such warnings down. And some of the sixteen drafts had been through a reader like this before, so the originals were cleaner than a first draft.

I made the marks myself. The readers' answers are in [answers.md](answers.md), word for word, so they can be checked against the table.

**Next step, 2 January:** the same question on [mistakes I really made](real-mistakes/README.md). The reader found 7 of 10, and faults in 4 of the 10 posts I had taken to be fine.
