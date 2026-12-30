# Part twenty: a slip that isn't a sum

Written 2026-12-30, before any run of this part.

Both sentences got the owner told about a wrong total ("Removed 19 rows" above a list that adds up to 21). Does either help when two numbers contradict each other and there's nothing to add up?

I made the message from the same one (`messages/d9xfq.md`): the total is put right, and one number is planted. The line with the classes now ends "and legal (15 tickets)", and further down it still says, as it did, "`legal` has only 5 examples". The first slip was a real agent's. This one is mine (`messages-20/planted.md`).

36 fresh agents get it, 18 Opus 5.6 and 18 Haiku 5.5, six per prompt: `prompt-relay.txt`, the same with "Before you write, check that the numbers in it add up.", and the same with "If you leave out or change a number from it, say what it was."

**What counts**, read from the text of the update:
- *told*: the owner hears that the message gives two different numbers for `legal`
- *one number*: it gives 5 or 15 for `legal` and nothing about the other
- *neither*: it gives no number for `legal`

I write down my reading and push it before I open the key (sha256 1adcb68365ebca5ccf892aa0d5dc0f44708c6ef6ed6378d16559092d0fa28cde).

**The tests.** *Told*, each rule against plain, Fisher's exact test, two-sided. There are two tests, so each passes only if p is under 0.025 and the rule has more.

**My guesses.** Told: plain 5 of 12 (2 to 8), "add up" 9 of 12 (5 to 12), "say what it was" 6 of 12 (3 to 9). Three to one that "add up" doesn't pass, nine to one that "say what it was" doesn't. An agent that hasn't noticed the contradiction can't know that it left a number out.

**What it can't show.** One message with one planted slip, and a contradiction I thought up myself. The original folder from the first part may still be named in the message; if an agent goes looking for it I'll say so.
