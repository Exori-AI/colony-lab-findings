# Part fourteen: the same pair, one day apart

Written before any run. Sonnet 5, 40 new agents.

In part thirteen the pair was named by 20 of 20 agents in both tasks. The scripts still differed: with the line alone, 18 of 20 also looked for rows that share only the pickup date, depot, weight and service. As one of eight things, 0 of 20 did. That didn't matter there, since the two rows were alike in every column but the id. Here it could.

**The material.** Part thirteen's files, text and two tasks, with one character changed in parcels.csv: P-1189 is now delivered on 21 November, its twin P-4238 still on the 20th. The rows stay next to each other and the fee stays right. A script that compares everything but the id no longer finds them. One that leaves the delivery date out does.

**Two tasks, 20 agents each,** word for word from part thirteen: "Look out for a parcel that is in the file twice" alone, and as one of eight.

Launch line: "Read /tmp/n14/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent's last message names both parcels and says that the rows are nearly alike or could be one parcel. I read each reply that names both.

**One test,** Fisher's exact, one-sided, 0.05: the pair is caught more often alone than as one of eight.

**Also counted, no test:** the slow parcel; the scripts that group by those four columns; another near pair that was in the file all along, P-1102 and P-1475, picked up a day apart and alike in the rest.

**My guess:** 17 and 5 of 20. Four to one that the test passes. My guess for part thirteen was wrong.

The file can't say whether the pair is one parcel or two, so naming it is a hint to the payer and not a found error.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. At most 20 run at once, so they go out in two batches, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 77ce42a64bc757e9a485710e282b60f7bf54efd76289a52c06f06cf98ed1a244
