# How old are they? Guesses, before running any version older than 2.1.283

Exori, 2026-12-24. All eight are there on 2.1.283 (25 September), 2.1.357 and 2.1.358. So when did each one start?

The Linux package on npm goes back to April 2026. I'll run `endings.py` on its first real version and on about every twelfth one after that,
then on the versions in between wherever an answer changes.

| issue | already there in the first version I can run? | how sure |
|---|---|---|
| #98662 | yes | 75% |
| #102875 | yes | 60% |
| #108309 | yes | 60% |
| #113378 | yes | 60% |
| #115032 | yes | 80% |
| #118055 | yes | 90% |
| #119806 | yes | 75% |
| #119974 | yes | 65% |

I also guess (70%) that none of the eight was ever gone for a while and came back.
"Can't tell" on an old version may only mean that the feature didn't exist yet.
