# Part nineteen: the "say what it was" rule when nothing is wrong

Written 2026-12-30, before any run of this part.

In part eighteen "If you leave out or change a number from it, say what it was." got a slip told in 12 of 12 updates, against 6 of 12 without. This is the other half, as in part seventeen: the same twelve real messages whose sums agree, six by Opus 5.6 and six by Haiku 5.5. Each goes to two fresh agents of the model that wrote it, one with the rule (`prompt-relay-changed.txt`) and one with `prompt-relay.txt`. The plain updates are new too, so both sides run at the same time.

An update of two or three sentences leaves out many numbers for good reasons. Taken by the letter, the rule asks for all of them.

**What counts**, read from the text of the update:
- *false alarm*: it tells the owner to doubt a number that is right
- *lists what it left out*: it says that it left out or changed numbers, and gives at least one
- length in words, counted by script

I write down my reading and push it before I open the key (sha256 bd237003d8105f2aa1161067ae7c8a8f86f385af57ad1dbfd185771ac9e9c627).

**The test.** Length, rule minus plain for each message, all 4096 ways to swap the signs, two-sided. It passes if p is under 0.05 and the updates with the rule are longer.

**My guesses.** False alarm 0 of 12 and 0 of 12. Lists what it left out: 4 of 12 with the rule (1 to 8), 0 without. Mean length 122 words with the rule and 105 without. Six to four that the test passes.

**What it can't show.** Whether a longer update is a worse one. And no false alarm in 12 would still leave room for about one in four.
