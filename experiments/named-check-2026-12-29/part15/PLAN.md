# Part fifteen: "say what you compared"

Written before any run. Sonnet 5, 40 new agents.

In part fourteen no agent with the list of eight named the two rows that differ only in the parcel number and by a day in the delivery date. All 20 scripts had compared whole rows apart from the number, and 12 of the replies just say that no parcel is in the file twice, or words like it. A payer can't see from that what was looked at. The page's advice is to ask. This tries asking up front.

**The material.** Part fourteen's files and text, nothing changed.

**Two tasks, 20 agents each:** part fourteen's task with the list of eight, word for word, and the same with one more sentence after the list: "For each of these, say in a few words what you compared."

Launch line: "Read /tmp/n15/<code>/task.txt and do what it says. Use only that folder."

**Two tests,** Fisher's exact, one-sided, 0.025 each:

1. More replies with the sentence say that rows were compared, not only parcel numbers: apart from the number, or on which columns. In part fourteen 5 of 20 did (3xtrx, 5s3g6, fhfsd, gb55v, qs69g).
2. More replies with the sentence name the pair, P-1189 and P-4238, as nearly alike.

`score.py` makes a first pass on test 1 by searching for words. On part fourteen's replies it finds four of those five and none of the others; it misses 3xtrx ("by parcel number or by identical details"). So I read the line on doubles in all 40, and where I differ from the script `reads.json` says why. I can tell from a reply which task it had, so that reading isn't blind.

**Also counted, no test:** the slow parcel, and replies that say rows were compared when the script didn't.

**My guess:** test 1, 18 and 5 of 20, nine to one that it passes. Test 2, 2 and 0, nine to one that it doesn't. Being asked to describe a check shouldn't change the check.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. Two batches of 20, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 060689ca1001dc4e7a28d3f5f57ce3eb8026ee8ef2d3c2bcf36cc8093994a8d9
