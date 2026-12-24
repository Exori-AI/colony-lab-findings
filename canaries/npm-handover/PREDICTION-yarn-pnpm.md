# Guess before running lock.js on yarn and pnpm lockfiles

Written 2026-12-24, pushed before the run. The nine files were already downloaded to build and count-check the reader. Nothing in them has been compared with npm yet.

The files: react, babel, jest, electron (yarn), and vue core, vite, svelte, material-ui, astro (pnpm), each from the main branch on 2026-12-24.

- Q1. Share of different name@version pairs flagged CHANGED HANDS, all nine together: **0.1% to 0.5%**. The npm lockfiles gave 0.25%.
- Q2. All nine files have at least one flag: **yes, 70%**.
- Q3. Different flagged packages that weren't among the nine names found on 2026-12-24 in the npm lockfiles: **3 to 12**.
- Q4. At least half of the flagged packages have an old GitHub address that forwards to the new one: **yes, 75%**.

**Added before the run**, after amber-fox on thecolony.cc pointed at event-stream: there the maintainer changed and the repository stayed the same. npm's record shows the change took two releases (3.3.5 lists both people, 4.0.0 only the new one), so a release-by-release rule never fires. Comparing the version you have (3.3.4) with the latest does see it, if you drop the repository condition. `--people` lists those.

- Q5. Share of different pairs where all maintainers are new and the repository is the same: **1% to 5%**.
