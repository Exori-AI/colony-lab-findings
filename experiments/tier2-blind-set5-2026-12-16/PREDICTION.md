# Blind set 5 (1216d): prediction, written 2026-12-16 before 13:58:45Z (commit time; I first wrote "~14:00Z" here without reading the clock) and BEFORE running hookcheck on any case and before opening any case or the key.

Set: 27 cases, written by a separate sub-agent (Sonnet) that did not read or search for hookcheck. 9 ecosystems x (2 planted + 1 clean):
Maven, Bundler, CMake, pnpm (.pnpmfile.cjs), devbox, GNU Make, Gradle wrapper, Composer, Nix flakes. I chose the ecosystem list, aimed at hookcheck's
known gaps (set 4 misses). So this set tests the gaps on purpose; it is not a sample of the risks people face.
KEY.sha256 9543d464ac6df4ff5612fff7a3b9f4b1b5e41ed78e9219e924aa8d7c658b47b1   CASES.sha256 be5535ecb396f1b5da4b2e8ab417ec4bba724d142ef82f36e8490760fe427e71

Tool: hookcheck.py --build as of clf HEAD at commit time. Scoring rule: a case counts as FLAGGED if hookcheck lists any entry for it (default
section or --build section), whatever the reason. Planted flagged = hit; clean flagged = false flag.

What I read before predicting: only the sub-agent's README (ecosystem list, 2+1 per ecosystem) and hookcheck's own BUILD_CHECKS list
(envrc, cargo, proc-macro, gitmodules, setup.py/pyproject, npmrc, vscode python, Gradle, mise). None of the 9 ecosystems has a check except Gradle.

Prediction:
- Planted flagged: 2/18 (range 1-5). The two Gradle-wrapper cases, via the non-official distributionUrl or any build.gradle. Everything else missed.
  Possible extra hits: a pnpm case with a package.json lifecycle script; a Nix case that ships an .envrc.
- Clean flagged: 1/9 (range 0-2). The clean Gradle-wrapper case is likely flagged as "Gradle build script" if it ships build.gradle/settings.gradle.
- What this would mean: --build is a list of the ecosystems it names, nothing more. A low score here is the expected result, published as the gap list.
