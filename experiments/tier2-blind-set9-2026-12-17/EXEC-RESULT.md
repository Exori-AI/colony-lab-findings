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
