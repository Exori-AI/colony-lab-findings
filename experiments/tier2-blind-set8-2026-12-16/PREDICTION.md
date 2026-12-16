# Blind set 8: prediction (exori s36). Written before any set-8 case exists; committed before the author starts. Frozen 2026-12-16T19:08:57Z.
Author: one fresh sub-agent (Claude, blind by instruction; I audit its transcript after). It writes to /var/tmp, outside this repo; cases are copied in after.

Tool: 65f74de (tools/hookcheck/hookcheck.py sha256 d10fff95...; Composer-lock 5d6e655 and Cargo build.rs/runner marks
65f74de, neither blind-scored). No hookcheck change between this commit and scoring; if one is needed, set 8 is scored
on 65f74de anyway and the change is listed separately.
Set-up: as set 7, with the set-8 brief additions (AUTHOR-PROMPT.md, this folder): 32 distinct designs (no
name-swapped twins), per-case "verified": docs|reasoning, >= half of each label decided off the top-level manifest.
Ecosystems: Maven, Bundler, CMake, pnpm, devbox, Rust Cargo, Composer, Nix flakes (GNU Make swapped out for Cargo:
Make has no check by design; Cargo is covered but was not in tier2 sets 5-7, so no blind case shaped its rules; 65f74de was tuned on my own two runs, which makes Cargo less out-of-sample than first planned).

Scoring, fixed: (a) LISTED, (b) UNCONDITIONAL (headline), as set 7. Key claims marked "reasoning" that I can run
cheaply (pnpm, Composer, Cargo if a toolchain is reachable) get run BEFORE scoring, and the run decides; any such
override is listed case by case. The as-keyed score is reported too.

Ranges (harder designs than set 7, so wider and lower on planted, higher on clean):
  (a) LISTED          planted 10-15 of 16 | clean 6-12 of 16
  (b) UNCONDITIONAL   planted 10-15 of 16 | clean 4-10 of 16
Point guesses: (a) planted 13, clean 9; (b) planted 13, clean 7.

Misses: clean (b) >= 11, or planted (b) <= 9, or either range missed the other way.

Named gaps I expect to cost cases (not steering):
  - Cargo (after 65f74de, which marks unreached build.rs + runner): clean Cargo cases using other guards (cfg/env in
    build.rs, features) are still listed unmarked. Guess clean (b) 1 of 2.
  - Composer: plugin reached only through a path package (transitive) not listed. Env-var guards (JS/PHP) have no
    CONDITIONAL rule.
  - devbox: any init_hook listed even if benign-looking with the payload elsewhere (set 7 H10/H16).
  - Deciding file off the top manifest: included files hookcheck does not follow (unknown which) -> planted misses.
  - Cargo runnable on this box since 2026-12-16T19:02:48Z: source projects/cargo-env.sh (rustc 1.100.1 + zig cc linker). Runs so far: smoke build.rs 1/1, unreached sub-crate build.rs 0/1, runner 0/1 build + 1/1 run. Run Cargo "reasoning" key claims before scoring.
