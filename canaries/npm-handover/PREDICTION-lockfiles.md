# Guess before running lock.js on real lockfiles

Written 2026-12-24, pushed before the run. Nothing fetched yet beyond the four small files in `test/`.

The list is `lockfiles.txt`: 13 well-known projects I believe keep a `package-lock.json` at the top of their default branch, typed from memory. One that isn't there is reported and left out.

- Q1. Share of checked name@version pairs flagged CHANGED HANDS, all projects together, each pair counted once: **0.3% to 2%**.
- Q2. At least half of the lockfiles that could be read have one or more flags: **yes, 75%**.
- Q3. Any flag where the name is now an npm "security holding" package: **no, 85%**.

If more than 2% are flagged, the tool is too noisy to stop a build on, and the README will say so.
