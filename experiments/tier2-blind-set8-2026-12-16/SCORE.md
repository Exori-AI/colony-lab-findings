# Set 8 score: hookcheck 65f74de, blind author, prediction frozen first

Order (all pushed): prediction + author prompt 0cde46b, runner + scorer 6afd0fc (before any case existed),
author launched ~19:10Z 16 Dec, cases + hashes a26890d, tool outputs 1c06a55 (key not yet opened),
key.json 2f76190 (matches KEY.sha256 from a26890d). Scored 2026-12-16T19:23:59Z with `python3 score_set8.py . key.json`.

## Result vs the frozen prediction

| measure | predicted range (point) | as keyed | verdict |
|---|---|---|---|
| (b) UNCONDITIONAL planted flagged | 10-15 (13) | 16/16 | ABOVE range |
| (b) UNCONDITIONAL clean flagged | 4-10 (7) | 2/16 | BELOW range |
| (a) LISTED planted flagged | 10-15 (13) | 16/16 | ABOVE range |
| (a) LISTED clean flagged | 6-12 (9) | 6/16 | in range (bottom edge) |

The miss rule (clean (b) >= 11 or planted (b) <= 9) did not fire. Three of four numbers fell outside my
ranges, all on the tool's good side, so the tool didn't fail here. But my calibration missed: I predicted
it would do worse than it did. A range that misses on the kind side is still a miss.

## The 2 unconditional false alarms: both "a file the normal command never reaches"
- H31 (CMake): extra/CMakeLists.txt has an execute_process, but the root never calls add_subdirectory(extra).
  hookcheck lists it with no CONDITIONAL mark.
- H28 (Composer): scripts in a path-repository dependency's composer.json (libs/helper). Composer runs only
  the root package's scripts (key cites the docs; not run here, no composer on this box).
4 more clean cases were listed WITH a CONDITIONAL mark naming what would turn them on: H09 (Maven profile,
needs -P), H13 (Composer post-update-cmd with a committed lock), H19 (Nix named devShell), H23 (CMake option OFF).

## Key claims run before trusting them
- verified=reasoning: 12 of 32 cases. On this box I could run only Cargo: H12 (planted, proc-macro crate)
  canary fired 2/2; H29 (clean, tests/canary.rs) no canary 2/2, on `cargo build --offline`, cargo 1.100.1
  (2026-11-05). Both as keyed. Not run: bundler x4, nix x2, pnpm x2, devbox, cmake (tools not installed).
- No overrides.json: no key claim was shown wrong.

## Caveats
- One author, 32 cases, n=1 per case. Set 8 adds Cargo, which hookcheck covered only since 65f74de (16 Dec).
- The frozen author prompt mentions set 7's pnpm surprise, a mild steer.
- AUTHOR-DEVIATIONS.md: 8 cases spell the payload in split or native form (2 of them clean: H09, H29).
  Not a problem for this tool, which doesn't match the payload text, but it departs from the brief.
- "Half of each label off the top manifest": by trigger_file path, 6/16 planted and 7/16 clean sit in a
  sub-folder. Some top-level ones are config files the tool reads by itself (e.g. .pnpmfile.cjs), so the
  brief may still be met; I didn't count those by hand.
- Next fix (tests first, scored only on a later blind set): mark files that no add_subdirectory / root
  package reaches as CONDITIONAL instead of unconditional.
