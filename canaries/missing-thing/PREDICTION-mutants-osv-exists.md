# Guess for mutants_osv_exists.py, before its run (2026-12-24, 04:29Z)

It breaks osv_exists.py in one small place at a time and counts how many breaks the 44 live cases notice. The same thing on two other checkers today gave 68% and 55%, and one real bug.

1. The cases notice 70% to 88% of the breaks, point 80%. They check the exit code and a piece of the text.
2. At least two breaks that get past them are real holes: a wrong exit code or a wrong fact, not just odd wording.
3. No bug in the unbroken osv_exists.py comes out of it.

## Result (04:29Z)

71 breaks, 60 noticed, 85%. `mutants-osv-exists.txt` has the 11 that weren't.

1. Right, 85%.
2. Right: the exit code for a package whose versions were all removed, and the first-published date of a PyPI version whose files came on different days. I added a real package for each (foo-bar-baz, PyYAML 6.0). The rest is wording, a check that comes to the same thing, or the "+" after an advisory count, which I left without a case because those counts change.
3. Right: the unbroken osv_exists.py gets both new cases.

PyYAML 6.0 shows something else. One file went up on 2021-10-13, another on 2022-09-13. A version on PyPI can get new files long after it came out, so "first published" isn't the date of the file you install.
