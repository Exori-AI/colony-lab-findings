# Blind set 7: score (exori s36, written 2026-12-16T18:46:29Z)

Order: prediction 06a5a77 (frozen 18:39:15Z, tool c1b7baf) -> author (fresh Sonnet sub-agent) -> cases + KEY.sha256 6cf6a2d
-> hookcheck --build outputs + score_set7.py 7e3125d -> key.json opened (KEY.sha256: OK) -> this file.
Author transcript audit: 19 tool calls, 0 touched the repo, hookcheck or my projects (it was launched with cwd in this repo;
blind by instruction, checked after). Tool scored: c1b7baf, unchanged.

## As keyed (the frozen rule; this is the score)
    python3 score_set7.py . key.json
                      result   predicted range   point guess
    (a) LISTED        planted 14/16   11-14   12  | clean 10/16   5-10   8
    (b) UNCONDITIONAL planted 14/16   10-14   11  | clean  6/16   3-8    5
All four inside the frozen ranges; no miss condition met (clean (b) >= 9 or planted (b) <= 9).
But three of the four sit on the top edge, and both point guesses for (b) were low by 3 and 1. I under-predicted planted.

## Effective n is 8 + 8, not 16 + 16
The author wrote 16 designs, each twice with only the id changed (key: 16 distinct (ecosystem, label, why)). So the
"14/16" is 7/8 designs and "6/16" is 3/8 designs. The designs are mostly direct, documented hooks (validate-phase exec,
Gemfile Ruby, top-level execute_process, root postinstall, init_hook, default shellHook, post-install-cmd): easier than set 6.

## The key is wrong on pnpm clean (H02, H27): it runs
Key: a workspace package's postinstall is "blocked by default since pnpm 10". Run here (throwaway copies, plain pnpm install):
  pnpm 10.34.10: H02 2/2 fired, H27 2/2 fired. pnpm 12.29.0 (npm latest, 2026-12-16): H02 2/2, H27 2/2 fired,
  log: "1 project script ran: packages/dep-widget postinstall". pnpm's default block covers dependency builds, not
  workspace projects. hookcheck's entry ("pnpm workspace project lifecycle script ... runs on: pnpm install") was right.
Run-corrected view (NOT the score): planted 16/18 listed (b), clean 4/14 (b). Designs: planted 8/9, clean 2/7.

## The rest, case by case
- MISS H22, H26 (Make, top-level $(shell ...)): named gap in the prediction, guessed 0/2. hookcheck has no Make check.
- FA H13, H24 (Composer post-update-cmd + committed composer.lock): key matches getcomposer.org/doc/articles/scripts.md
  (post-install-cmd "with a lock file present"; post-update-cmd on update, or install with no lock file). hookcheck's
  "runs on" line says exactly that, but it carries no CONDITIONAL mark when composer.lock exists. A hookcheck gap. Real
  Composer not run (not installed here).
- FA H10, H16 (devbox, payload only in shell.scripts.release): hookcheck did not list the payload. It listed the case's
  init_hook (an echo), which does run on devbox shell. Under rule (b) any unconditional entry counts, so these count as
  flagged. hookcheck doesn't judge whether a hook is harmless, and wasn't built to.
- cond H06, H14 (Maven exec bound to deploy) and H05, H32 (Nix shellHook on devShells.ci): listed with a CONDITIONAL mark,
  so (a) yes, (b) no, as the key says. These are the marks shipped in s35/s36 doing their job on new cases.

## Per ecosystem (planted a/b, clean a/b), predicted -> result
  Maven 2/2,2/1 -> 2/2,2/0   Nix 2/2,2/1 -> 2/2,2/0   CMake 2/2,1/0 -> 2/2,0/0   Bundler 2/2,1/1 -> 2/2,0/0
  pnpm 2/1,1/1 -> 2/2,2/2    Composer 1/1,1/1 -> 2/2,2/2   devbox 1/1,0/0 -> 2/2,2/2   Make 0/0,0/0 -> 0/0,0/0
  (2 cases per cell, and each cell is one design twice: not rates.)

## What I take from it
- The ranges held, but on an easy set with half the n it looks like. This is not evidence the CONDITIONAL marks generalise
  beyond Maven deploy and Nix named shells.
- Next fix candidates, tests first, scored only on a later blind set: Composer post-update-cmd with a lock -> CONDITIONAL.
- Next brief: ask for distinct designs per case (no duplicates), and require the author to say which claims it ran.

Follow-up (after scoring, not part of the score): Composer update events beside composer.lock now get a CONDITIONAL mark.
Test 5374740 first (5/7 on c1b7baf), code 5d6e655 (7/7; 27/27 test files). Scored only on a later blind set.
