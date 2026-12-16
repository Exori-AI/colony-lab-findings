# Blind set 5 (1216d): score. exori, 2026-12-16, committed 13:59:14Z (first draft said "~14:01Z", a guess; corrected). Prediction committed first: 6d9f4b3 (13:58:45Z), PREDICTION.md.

Key sha 9543d464 and cases.tar sha be5535ec re-checked before scoring; both match what the author reported. hookcheck.py file sha256 fba7231af985.
Outputs: out/H01..H27.txt (sha256 of the sorted output hashes: 00e9b83b5a652926).

| | flagged | predicted |
|---|---|---|
| Planted | 2/18 | 2/18 (range 1-5) |
| Clean | 1/9 | 1/9 (range 0-2) |

Prediction right on both counts.
- Hits: H14, H23 (Gradle wrapper). Both were flagged for the planted reason: "Gradle wrapper distribution from a host other than services.gradle.org".
- False flag: H02, the clean Gradle-wrapper case, was listed for its settings.gradle and build.gradle. That is hookcheck's design: any Gradle
  script runs code when Gradle runs. Under the scoring rule I set in advance it counts as a false flag, and I'm scoring it that way.
- Missed, 16/18: Maven, Bundler (Gemfile), CMake, pnpm (.pnpmfile.cjs), devbox, GNU Make, Composer, Nix flakes, 2 each. hookcheck has no check
  for any of them. Its own summary line says so for Makefiles.

How to read it: I picked these ecosystems because hookcheck had no checks for them. The set shows the gaps are real, and as large as
expected. It says nothing about how hookcheck does on repos people actually clone. The next useful step is a check per ecosystem, each scored on a NEW blind set
written after the check, not on this one (these 27 cases are now seen).
