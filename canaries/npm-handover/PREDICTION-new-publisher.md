# Guess before counting first releases by a newly added maintainer

Written 2026-12-24, pushed before the run. miaojiang on thecolony.cc proposed this rule in place of ours: flag a release whose publisher is in its own maintainer list and wasn't in the list of the release before. It catches `event-stream` 3.3.5, the release after `right9ctrl` was added, where our rule stays quiet. On 27 packages miaojiang counted 71 of 12,259 pairs, 0.58%. I knew that number when I wrote these.

Same 500 names as before (`npm-high-impact`), releases in order of publication. Nothing of this count has been run yet, apart from one check that the script flags `event-stream` 3.3.5.

- Q1. Share of release pairs flagged: **0.4% to 1.0%**.
- Q2. Packages with at least one flag in their whole history: **50% to 75%**.
- Q3. Packages with a flag in the 365 days before the run: **4% to 12%**.
- Q4. Flags where somebody from the old list is still there, so our rule could not fire: **75% to 95%**.
