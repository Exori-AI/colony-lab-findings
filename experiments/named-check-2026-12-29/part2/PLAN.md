# Part two: the same file with and without the price list

Written 2026-12-29T20:45Z, before any run of this part.

Part one ended in advice: give the agent the price list. That came from comparing two different files, so it was a lead. This tries it on one file, the 160 parcels of part one with the same 15 faults.

**Runs:** 36 new agents, all Haiku 5.5, 12 per set-up. All get the general question from part one, "Also check whether anything in the data looks wrong, and name those parcels by id."

- list: parcels.csv and the price list. The same prompt as "general" in part one, run again.
- none: only parcels.csv. The prompt doesn't mention a price list.
- told: only parcels.csv, and one more sentence: "The fee should depend only on weight and service, but I don't have the price list."

The list can be worked out from the file: each band and service has far more right fees than wrong ones.

**Two tests,** exact permutation, one-sided, each at 0.025, both on wrong fees named, out of 8:

1. more with "list" than with "none".
2. more with "told" than with "none".

Also printed, no test: the other faults, and sound parcels named. A reply without the list may give the ids of sound parcels as examples, so I read every reply that names one and say what it says about it.

**My guesses,** wrong fees named, mean of 8: list 8, none 5, told 7.5. Test 1 confirmed about four to one. Test 2 about even, because "none" may be too good already, as in part one. All three of my guesses there were wrong.

An agent that opens a price list outside its own folder is reported and left out, and so is a run without a finished reply. No runs get added afterwards.
