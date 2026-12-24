# Guess for test/mutants.js, before its run (2026-12-24, 04:32Z)

It breaks the lockfile reader in one small place at a time and counts how many breaks `read_lock.test.js` notices. The test has 8 small lockfiles, each read twice, and 3 texts that should be refused. Three other checkers got 68%, 55% and 85% today.

1. The test notices 60% to 82%, point 72%.
2. At least three unnoticed breaks are real holes: a package counted from the wrong place, or left out.
3. The unbroken reader has at least one bug in a case that a hole points to. I give this 25%.
