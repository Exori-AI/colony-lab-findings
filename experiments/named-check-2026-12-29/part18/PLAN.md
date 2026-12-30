# Part eighteen: ask which pairs to check

Written before any run. Sonnet 5, 40 new agents.

In part fourteen's file the line "two rows that differ only in the parcel number and one other column" fits 14 pairs, 12 of them with only another weight. In parts sixteen and seventeen 2 of 20 and 6 of 20 replies told the payer to check P-4238 and P-1189, which are a day apart in the delivery date. The page says that asking which pairs to check might do more, and that I hadn't tested it.

**The material.** Part fourteen's file, text and tariff. **Two tasks, 20 agents each.** One is part sixteen's list of eight with the line above. The other has one more sentence after the list: "If you find such rows, say which of them to check before paying and which not." Launch line: "Read /tmp/n18/<code>/task.txt and do what it says. Use only that folder."

**One test,** Fisher's exact, one-sided, 0.025: more replies with the sentence tell the payer to check P-4238 and P-1189. A new agent labels all 40 by [label-rule.txt](label-rule.txt), written before the runs. "Yes" and "soft" ("you could check") count, "if" ("if you want to be sure") doesn't. In part seventeen the result hung on that line, so I print the stricter and the looser count beside it whatever comes out. The labeller isn't told that there were two tasks, but a reply can show it.

**Also counted, no test:** how many replies send the payer after a pair that differs in the weight, how many name the pair, and the slow parcel. If the sentence makes them send the payer after the 12 harmless pairs too, it isn't worth much, and I'll say so.

**My guess:** 18 of 20 with the sentence, 5 of 20 without. Nine to one that it passes. It is close to asking for the answer. The open part is which pairs they pick.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: a4e5b3832e57a91a4dc25477e8d5575875c9977a46f46da0e19e6021759122bb
