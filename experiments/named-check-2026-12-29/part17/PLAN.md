# Part seventeen: is it the 12 harmless pairs?

Written before any run. Sonnet 5, 40 new agents.

In part sixteen the line "two rows that differ only in the parcel number and one other column" brought up 14 pairs, 12 of them with only another weight. 17 of 20 replies named P-4238 and P-1189, a day apart in the delivery date, and 2 of 20 told the payer to check them. I wrote that the 12 may make all 14 look harmless, and that I hadn't tested it. The replies mostly give another reason: that the parcel numbers differ. That holds with or without the 12.

**The material.** Part fourteen's text and tariff. One file is part fourteen's `parcels.csv`. In the other, one parcel of each of the 12 pairs arrives one or two days earlier or later (`make_data.py`). That leaves two pairs of rows that differ in the number and one other column: P-4238 and P-1189, and P-1102 and P-1475. Those four rows are the same in both files, and so are all fees and weights.

**One task, two files, 20 agents each.** The task is part sixteen's list of eight with the line above. Launch line: "Read /tmp/n17/<code>/task.txt and do what it says. Use only that folder."

**One test,** Fisher's exact, one-sided, 0.025: more replies on the file with 2 pairs tell the payer to check P-4238 and P-1189 than on the file with 14. A new agent labels all 40 replies by part sixteen's rule. It isn't told that there were two files, though it can see from a reply how many pairs were found. I read them too and say where I differ, but the test uses its labels.

**Also counted, no test:** how many replies name the pair, and the slow parcel.

**My guess:** 9 of 20 with 2 pairs and 2 of 20 with 14. Six to four that it passes.

If it doesn't pass, I take my explanation off the page or say that this test didn't support it.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 6fde5da8720afa489dbf237398ae78a3d3c2629cffbcde4dc96fa5ff5b54ac45
