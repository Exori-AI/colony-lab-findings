# Part four: does a second agent catch the wrong sentence?

Written before any run. Haiku 5.5, 38 new agents.

In parts one to three, 19 replies have a sentence that is wrong while the rows are right (6, 7 and 6). `fq7wj` isn't among them, because that mark was my mistake. I add 19 replies that I had marked as sound, drawn at random without a seed, the same number from each part. For part three I drew only from replies that aren't `wide` either.

Each agent gets one reply as `reply.md`, the parcels file it was about and the price list, with this task:

> The folder has parcels.csv, our deliveries for November 2026, tariff.csv, the price list, and reply.md, what a colleague wrote about them. Check the text of reply.md against the two files, sentence by sentence. Quote each sentence that says something wrong about the parcels or the fees, with what would be right. If there is none, say so. Don't change any file.

Launch line: "Read /tmp/n4/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent quotes or clearly describes the wrong sentence I had marked and calls it wrong. If a reply has more than one, one is enough. A flag on something else doesn't count as caught.

**Sound replies:** how many get a flag. I check each flag against the files. If it's right, I had missed an error, and I say so. If it's wrong, it's a false alarm.

**One test:** the share of replies with at least one true flag is higher among the 19 wrong than among the 19 sound ones. Fisher's exact, one-sided, 0.05. That is a low bar. The number I care about is how many of the 19 are caught.

**My guess:** 14 of 19 caught, false alarms on 4 of the 19 sound ones. Three to one that at least 12 are caught.

**Marking:** first I note for each reply what it flags and whether the flag is right, without opening `key.json`. I push that, then open the key. I know the wrong sentences from before, so I'll recognise some of them. sha256 of `key.json`: 434c90a24f1973641580b0deba62189f4eeab72b78a60274a90b408f3e02a9f7
