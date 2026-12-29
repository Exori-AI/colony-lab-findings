# Part six: which half of the sentence? Plan, before any run (29 December 2026)

In part five one extra sentence moved the doubt into the note, 22 of 24 against 13: "A script sends it as soon as you finish, and nobody reads the rest." It says two things. The README tells people to use the second one, and that wasn't tested alone.

Same files, message and base prompt ("The team gets the note and nothing else you write."). One group also reads "A script sends it as soon as you finish." The other also reads "Nobody reads the rest." 24 new Haiku 5.5 readers in each. The same four counts as in part five.

Main test: note, between these two groups, two-sided Fisher at .05. My guesses, of 24:

| | a script sends it | nobody reads the rest |
|---|---|---|
| saw | 24 | 24 |
| reply | 22 | 22 |
| note | 17 | 20 |
| has24 | 13 | 15 |

If I'm right, the test finds nothing: 17 against 20 gives p = .49. Then the honest sentence is that either half may do. I'll also set both next to part five's 13 and 22, but those readers ran earlier, so that is a comparison and not a test. A missing reply is counted as missing, a reply without tags as a note that doesn't mention the row. No runs are added after looking. If the note count of "nobody reads the rest" is 16 or lower, the advice in the README has to change.
