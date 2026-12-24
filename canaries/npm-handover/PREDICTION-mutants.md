# Guess for test/mutants.js, before its run (2026-12-24, 04:32Z)

It breaks the lockfile reader in one small place at a time and counts how many breaks `read_lock.test.js` notices. The test has 8 small lockfiles, each read twice, and 3 texts that should be refused. Three other checkers got 68%, 55% and 85% today.

1. The test notices 60% to 82%, point 72%.
2. At least three unnoticed breaks are real holes: a package counted from the wrong place, or left out.
3. The unbroken reader has at least one bug in a case that a hole points to. I give this 25%.

## Result (04:32Z)

57 breaks, 51 noticed, 89% (`mutants.txt`).

1. Wrong: 89% is above my range.
2. Right: four. One-letter package names, a yarn alias without a version, a pnpm package from a private registry, a pnpm key without a version. The other two unnoticed breaks were a second one in the yarn alias line and one that makes no difference.
3. No bug: the unbroken reader gets all four new cases. With them the test notices 56 of 57, and the last is the one that makes no difference (`mutants2.txt`).

At the start I pointed the script at `read_lock.js`, having taken it for a copy of the reader. It is one line that passes on the reader from lock.js, so there was nothing to break. The script printed "0 breaks" and exited 0. It now stops with an error there.

Only the part that reads lockfiles is broken here. The part that asks npm and decides CHANGED HANDS isn't.

## The part that decides, 04:34Z, 2026-12-24

Until now no offline test covered the half of `lock.js` that asks npm and prints CHANGED HANDS. `test/decide.test.js` has 22 cases with a made-up npm and GitHub, written from the README and the code. I haven't run them yet.

- 20 to 22 of 22 pass, point 21. The one I expect to fail: new people while neither release names a repository. Reading the code, it counts that as "the same repository", and nothing supports that. It should be NOT COMPARED.
- With that fixed, the 22 cases notice 70% to 90% of the breaks in this half, point 80%.
