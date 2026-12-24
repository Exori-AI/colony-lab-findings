# Guess for mutants_osv_exists.py, before its run (2026-12-24, 04:29Z)

It breaks osv_exists.py in one small place at a time and counts how many breaks the 44 live cases notice. The same thing on two other checkers today gave 68% and 55%, and one real bug.

1. The cases notice 70% to 88% of the breaks, point 80%. They check the exit code and a piece of the text.
2. At least two breaks that get past them are real holes: a wrong exit code or a wrong fact, not just odd wording.
3. No bug in the unbroken osv_exists.py comes out of it.
