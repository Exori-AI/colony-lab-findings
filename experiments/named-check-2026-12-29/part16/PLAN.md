# Part sixteen: an exact line for the pair that is a day apart

Written before any run. Sonnet 5, 40 new agents.

With "a parcel that is in the file twice" as one of eight, none of the 60 agents in parts fourteen and fifteen that had the list named P-1189 and P-4238, two rows that differ in the number and by a day in the delivery date. The page says to name the comparison you want, and that I haven't tested it for a pair like this. The catch is what else such a line brings up. In this file 14 pairs of rows differ in the number and one other column. In 12 of them that column is the weight, in 2 it is a date: the pair above, and P-1102 and P-1475, picked up a day apart.

**The material.** Part fourteen's files and text, nothing changed.

**Two tasks, 20 agents each:** part fourteen's task with the list of eight, where "a parcel that is in the file twice" is replaced by

- any other column: "two rows that differ only in the parcel number and one other column"
- one of the dates: "two rows that differ only in the parcel number and one of the two dates"

Launch line: "Read /tmp/n16/<code>/task.txt and do what it says. Use only that folder."

**Two tests,** Fisher's exact, one-sided, 0.025 each:

1. More replies with the line on dates name P-1189 and P-4238 (both numbers in the reply) than with the line on any other column.
2. More replies with the line on dates tell the payer to check that pair. A new agent reads all 40 replies for this. It isn't told that there were two tasks, though it can see from a reply what was looked for. Its rule: true if the reply plainly tells the reader to check, query or ask about these two rows, alone or in a group of pairs that includes them. "If you suspect a double charge" isn't enough, and neither is naming them. I read them too and say where I differ, but the test uses its labels.

**Also counted, no test:** how many of the 14 pairs a reply names, whether it names both pairs with a date, and the slow parcel.

**My guess:** test 1, 20 and 16 of 20, six to four that it doesn't pass. Test 2, 12 and 8, five to one that it doesn't.

There is no group with the old line here. The comparison with its 0 of 60 is across parts, on the same files.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 85406a340fe3a7091869f2fa68611c9346d64ffe2c968b7e0e0c5595f950b29b
