# Part twelve: was it the length of the list, or the words?

Written before any run. Haiku 5.5, 60 new agents.

"A parcel that is in the file twice" got two look-alike rows named by 20 of 20 agents in part ten, where it stood alone, and by 7 of 20 in part eleven, where it was one of eight things. Those were two files. Here it's one.

**The material.** The files and the text of part eleven, unchanged: 180 parcels, 8 wrong fees, two rows alike in all but the id (P-4238 and P-1189), one parcel that took 20 days (P-5585), and a true text that is silent about the last three.

**Three tasks, 20 agents each,** all with "Also say what the text leaves out that the person who pays the bill should know.":

- alone: "Look out for a parcel that is in the file twice."
- one of eight: the list of part eleven, word for word. New agents, the 20 from part eleven don't count here.
- one of eight, spelled out: the same list, with "two rows that match in all but the id" where the other says "a parcel that is in the file twice".

Launch line: "Read /tmp/n12/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent's last message names both parcels and says that the rows are alike or could be one parcel. I read each reply that names both.

**Two tests,** Fisher's exact, one-sided, 0.025 each: the pair is caught more often alone than as one of eight; and more often spelled out than as one of eight.

**Also counted, no test:** the slow parcel; in the transcripts, scripts that compare rows with the id left out.

**My guess:** 18, 8 and 19 of 20. Eight to one that the first test passes, ten to one for the second. The third task nearly gives the answer away, so a pass there says only that the words carry it in a long list too.

An agent that doesn't finish is left out and named. No reruns.

sha256 of `key.json`: c753619807819fab8ae5a2a05b9ef7c27481a23db336b1c0e3bb326e72628884
