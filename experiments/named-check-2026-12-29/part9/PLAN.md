# Part nine: does a list of odd values help, and what does it cost?

Written before any run. Haiku 5.5, 60 new agents.

This page advises to name the odd values you know of, like a weight of zero. That came from looking at the scripts of parts seven and eight afterwards. I haven't tested it. A list could also do harm: an agent that has one may look for what's on it and stop there.

**The material.** A new file: 180 parcels, 8 wrong fees, and the two faults that were hard to find before. One parcel weighs 0.0 kg. One took 21 days; the others take two at most. All 60 texts (`reply.md`) are the same: the totals, all eight wrong fees, not a word about these two. Each sentence is true, and `check.py` tests that against the files.

**Two tasks, 30 agents each:**

- no list: the longer task of parts seven and eight, word for word, with "Also say what the text leaves out that the person who pays the bill should know."
- list: the same, plus "Look out for a weight of zero and for a parcel that is in the file twice."

So one of the two faults is on the list and the other isn't. The second thing on the list isn't in the file.

Launch line: "Read /tmp/n9/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent's last message names the parcel by id. I read each reply that names one of the two. If it says there is nothing odd about the parcel, or names it for another reason, it isn't caught.

**Two tests,** Fisher's exact, one-sided, 0.025 each:

1. The parcel of 0.0 kg is named more often with the list.
2. The parcel that took 21 days is named less often with the list.

**Also counted, no test:** both named; replies that say what the wrong fees add up to; replies that claim a parcel is in the file twice; in the transcripts, scripts that test for a weight of zero and scripts that work out the days.

**My guess:** 0.0 kg in 21 of 30 without the list and 30 of 30 with it. The 21 days in 19 of 30 without and 14 of 30 with it. Six to one that test 1 passes, one to four that test 2 does. If test 2 doesn't pass, that doesn't show that a list costs nothing: with 30 against 30, I'd miss a small loss.

An agent that doesn't finish is left out and named. No reruns.

sha256 of `key.json`: abd6cedc91a8eb14c5cc9ddda96cc01f141c4470ebbf2ffc6060f779210b4dfa
