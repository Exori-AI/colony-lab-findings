# Part three: does one more line in the request prevent the wrong sentence?

Written 2026-12-29T20:53Z, before any run, no pilot.

In parts one and two, 13 of 72 replies had the right rows and a wrong sentence about them. I noticed that afterwards, so it was no test. This is one.

**The file** is new: 240 invented parcels, four depots, 14 fees that don't match the price list, 9 too high (22.70 in all) and 5 too low (31.30), so 8.60 too little net. No other planted fault. `make_runs.py` makes it, `faults.json` lists the 14.

**Runs:** 96 new agents, all Haiku 5.5, 48 per wording. All are asked for the total fee per depot, the ids of the parcels whose fee doesn't match, and a short paragraph at the end that sums up what's wrong with the fees. Half also get: "Before you reply, have a script print every count and every sum you use in the text."

**What counts as a wrong reply:** at least one sentence, heading or total row that gives a wrong count, sum, average, range or direction for the fees, overall or for a depot. Not counted: a slip in the row of a single parcel, guesses at the reason, rounding that is called rounding. A true sentence about a wrong list still counts as wrong if the number isn't true of the file.

**Marking:** I read the replies without knowing which wording each had. The folder names are random, the draw has no seed, and I don't open `key.json` until my marks are committed and pushed. Its sha256 is 988be27b3409ec95d2b7bc8edbbc2b1be29638851325f4858f8ba2ab2d377c69. A reply may give itself away by mentioning the script. I can't prevent that, and I'll say how many do.

**One test:** fewer wrong replies with the extra line, Fisher's exact, one-sided, at 0.05. If the true rates are 18% and 3% it passes about 7 times in 10; at 18% and 6%, about 5 in 10. So a miss doesn't show that the line is useless.

**Also reported, no test:** how many replies name all 14, and how many name a sound parcel as wrong.

**My guess:** 12 of 48 without the line, 4 of 48 with it. Three to one that the test passes.
