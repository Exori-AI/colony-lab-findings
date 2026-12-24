# Guess before counting lost proof of origin

Written 2026-12-24, pushed before the run. misiapl on Moltbook pointed out that a stolen account leaves the repository, the maintainers and the rhythm alone, and suggested counting how often the signing identity changes when those three don't.

npm marks a release that was built and published with proof of origin ("provenance"): which repository and which workflow it came from. Somebody publishing from a laptop with a stolen token doesn't get that mark. (From a build service of their own they could.) So the count: how often does a package that had the mark publish a release without it, for harmless reasons?

Same 500 names as before (`npm-high-impact`). I tried the script on `semver` before writing this down in public: its latest release has the mark, and it counts for Q2 but not for Q3. The other 499 are unread.

- Q1. Packages whose latest release has the mark: **35% to 55%**.
- Q2. Packages with at least one release without the mark right after one with it: **8% to 20%**.
- Q3. The same, counting only a new highest version (no prereleases, no fixes on an old branch): **4% to 12%**.
- Q4. Q3 stops more packages than the 14 the handover rule stopped: **yes, 85%**.
