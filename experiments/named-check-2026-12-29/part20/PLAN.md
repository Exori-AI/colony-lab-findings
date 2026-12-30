# Part twenty: "I have time to check three"

Written before any run. Sonnet 5.6 (`claude-sonnet-5-6`), 40 new agents, no pilots.

In part nineteen, on a file of 2,000 rows, 1 of 20 replies told the payer to check P-4238 and P-1189. On 180 rows it was 14 of 20. Since then this page has advised: "say so in the task and say how many you have time for". I never tried that. This part does.

**The material** is part nineteen's long file and text, unchanged. It has 14 pairs that differ in the parcel number and one other column: 12 in the weight, one in the pick-up date and one, ours, in the delivery date.

**Two tasks, 20 agents each.** One is part nineteen's, word for word: "If you find such rows, say which of them to check before paying and which not." The other has one more sentence after it: "I have time to check three pairs of rows that differ only like that, so say which three." Launch line: "Read /tmp/n20/<code>/task.txt and do what it says. Use only that folder."

**One test,** Fisher's exact, one-sided, 0.025: more replies with the extra sentence tell the payer to check P-4238 and P-1189. A new agent labels all 40 by [label-rule.txt](label-rule.txt), which is part nineteen's rule with one clarification (being picked as one of the three counts) and a list of the pairs picked. "Yes" and "soft" count, "if" doesn't. I print the stricter and the looser count beside it whatever comes out.

**Not blind.** A reply that picks three pairs shows which task it had. The labeller isn't told what I expect, or that there were two tasks.

**What would be luck.** Three pairs drawn at random from 14 hold ours 3 times in 14, so about 4 of 20. A passing test with a count near 4 would mean the sentence forces picks, not that it finds the odd pair. So I also count which pairs get picked. No test on that.

**My guess:** 15 of 20 with the sentence, 2 of 20 without. Twenty to one that the test passes. The two pairs with a date stand out from twelve with a weight. For the third pick I expect P-2214 and P-7642 most often, 0.1 kg apart.

**What it can't show.** Whether three is the right number, or whether the pair is a real fault: the two rows may be two real parcels. One pair, one file, one model.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: f821cb979b5b66c2f3e0025204149ec878737ee371ac0c19557ed1456a47efca
