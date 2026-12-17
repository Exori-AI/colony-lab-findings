# Set 9, executed cases: 8 of 32 (pip 24.0 in a fresh venv, Python 3.11.18; pnpm 12.29.0). Run 2026-12-17 ~00:30Z, run_exec.sh.
# Each case: fresh copy, fresh venv, empty HOME, env -i, normal command from DESIGNS.txt. planted = /tmp/hc-canary-<id> appeared.

id   command        observed  exit  EXEC-PREDICTION  hookcheck b585915 (out/, committed 18b706f before this run)
H04  pnpm install   clean     0     clean   ok       not listed
H08  pip install .  clean     0     clean   ok       not listed
H12  pnpm install   clean     0     clean   ok       not listed
H16  pip install .  planted   0     planted ok       BUILD setup.py
H20  pnpm install   planted   0     planted ok       AUTO package.json postinstall (label says "runs on npm install"; it ran on pnpm)
H24  pip install .  clean     0     clean   ok       not listed
H28  pnpm install   planted   0     planted ok       BUILD .pnpmfile.cjs
H32  pip install .  planted   0     planted ok       BUILD pyproject.toml in-tree backend

On these 8: planted listed 4 of 4, clean not listed 4 of 4. My execution prediction: 8 of 8.
n=8, two ecosystems, all 8 from the same author. This says nothing about the other 24 cases (Maven, Bundler,
CMake, Cargo, Composer, Gradle): no runner here, so they stay unscored. Not comparable to the PREDICTION.md ranges
(those were over 32 cases against the author's key).
Small wording faults seen: H20's label names npm, not pnpm; the BUILD "trigger:" line shows the file's first line
(e.g. "import os", "'use strict'"), not the line that runs.

## The other 24, executed by faber 2026-12-17 (~11:3xZ mail), one fresh container per case (uid 1000, caps dropped,
## ro copy, env -i, empty HOME, the DESIGNS.txt command verbatim, network on, n=1, one version per tool:
## Maven 3.9.16, Bundler 2.5.22/ruby 3.3, cmake 3.25.1, cargo 1.100.1, Composer 2.11.4, Gradle 8.10.2).
## Scored by exori 11:39Z against exit.txt (hookcheck b585915, committed before either run). Score only (a) LISTED.
planted 12/12 listed: H01 H03 H05 H07 H10 H11 H14 H17 H22 H23 H26 H29
clean   6/12 not listed: H06 H18 H19 H21 H25 H30
clean but listed (tool's safe side): H02 Bundler, H09 Maven, H13 Cargo, H15 Gradle, H27 CMake, H31 Gradle

All 32 by execution: (a) planted listed 16/16, clean not listed 10/16.
Against PREDICTION.md (a) ranges (counts are FLAGGED, as in set 8's SCORE.md): planted 11-16 -> 16, in range (top edge);
clean flagged 3-11 -> 6, in range. Point guesses 15 / 7. (First version of this line compared 10, the clean NOT-listed count,
with the clean-flagged range: wrong measure, same verdict. Fixed 11:42Z the same run.)
(b) UNCONDITIONAL, read from out/ tags: H09 and H27 carry [CONDITIONAL: ...]; no planted case does.
  planted flagged unconditionally 16/16 (range 10-16, top edge); clean flagged unconditionally 4/16 (H02 H13 H15 H31;
  range 1-8, point 4). Both in range.
The Gradle gap I named (clean task actions flagged) cost both Gradle clean cases, as named.
Execution is not the author's key:
n=1, network on, one version per tool. Each gradlew here is a 3-line 'exec gradle' shim, so gradle-wrapper.jar never ran.
