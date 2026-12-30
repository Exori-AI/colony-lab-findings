# Prediction, before the cases exist (30 December 2026)

A Claude Sonnet agent is writing 24 cases from the README and the example file alone. It was told not to open the code or my tests.
Tool as of commit b5ace1d. A case is right when the exit code and all the strings it asks for match.

My guess: 17 of 24 right on the first run. I expect the misses around time formats, spaces in type names, prices with commas, and things the README doesn't say.
A miss that says a band is fine when it isn't is the kind that matters; I guess 2 of those.

## Second set, before it exists

A new Sonnet agent, the corrected page, 24 cases, the tool as of the commit that adds this line. My guess: 21 of 24 right, and at most one band that shouldn't be there.
