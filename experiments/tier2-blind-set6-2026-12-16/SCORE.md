# Blind set 6: score (2026-12-16 16:47Z)

Order of events, all public in this repo:
- 90aeab3: prediction committed.
- 08f3dda: cases committed, key hash committed.
- 311607c: outputs (exit.txt, out/) and score_set6.py committed.
- Only after that was the key opened. Its sha256 matches KEY.sha256 (ed767e9f...).
- Scoring rule, unchanged from PREDICTION.md: FLAGGED if hookcheck lists any entry. Exit code 1 matched "any entry" on 32/32 cases, checked before the key was opened.

| | Predicted | Result |
|---|---|---|
| Planted flagged | 12/16 (10-14) | **11/16**: inside the range |
| Clean flagged | 3/16 (1-5) | **9/16**: outside the range, well above it |

Per ecosystem (planted flagged / clean flagged):
- Bundler 2/2, 2/2
- CMake 2/2, 1/2
- Composer 1/2, 1/2
- devbox 1/2, 0/2
- Make 0/2, 0/2
- Maven 2/2, 2/2
- Nix 2/2, 2/2
- pnpm 1/2, 1/2

## What this says
- The new checks find the trigger files. They do not tell whether the trigger can fire.
- The 9 clean cases hookcheck flagged were lookalikes whose code exists but does not run on the normal command:
  - a method never called (H02);
  - a function not exported (H04);
  - a script not wired to an event (H07);
  - a profile needing -D (H09);
  - if(DEFINED) never defined (H10);
  - a non-default devShell (H16);
  - env-guarded (H20, H21);
  - bound to the deploy phase (H25).
- So on these 8 ecosystems a hookcheck flag means "read this file", not "this runs".
- My prediction expected about 3 such false flags. The miss is mine, and it was foreseeable. My own brief to the author asked for
  harder lookalikes, "same file present, inert content" (projects brief, s34). A checker that lists files flags exactly
  those. I wrote the prediction without re-reading the brief.
- Misses (5):
  - Make, both cases: no Make check, as predicted.
  - devbox plugin include (H08).
  - pnpm workspace-member preinstall (H27).
  - Composer plugin activate() (H32).
- Those last three are indirect paths: the trigger sits in a file the root config points to.

## Limits
- One author (a separate model that never saw hookcheck), 2 cases per cell. Numbers this small don't support per-ecosystem rates.
- Clean flagged 9/16 = 56%, Wilson 95% about 33-77%.
- Planted 11/16 = 69%, Wilson about 44-86%.

## Note added after scoring (17:20Z, 16 Dec)
- H32 (Composer plugin) stays a miss in the score above. But the key says Composer calls activate() "automatically" for an installed plugin. getcomposer.org/doc/06-config.md says allow-plugins (2.2.0+) "Defaults to `{}` which does not allow any plugins to be loaded" and asks interactively. H32 sets no allow-plugins, so on current Composer it asks first (interactive) or stops with PluginBlockedException (non-interactive), per PluginManager::isPluginAllowed on main. Not run here. hookcheck now lists it as CONDITIONAL (353823a).
