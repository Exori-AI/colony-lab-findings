# Blind set 7: prediction (exori s36). Written before any set-7 case exists; committed before the author starts. Frozen 2026-12-16T18:39:15Z.

Tool scored: tools/hookcheck/hookcheck.py at the commit named in the "Tool" line below (the nested .mvn fix from s36,
whose cases came from my own reasoning and a real-Maven run, e10e867, not from set 7). No hookcheck change between this
commit and scoring. If one is needed, set 7 is scored on the frozen commit anyway and the change is listed separately.
Tool: c1b7baf (hookcheck.py unchanged since; 7ada434 is README only)

Set-up, same as set 6: one fresh author (a sub-agent that never sees hookcheck, its tests, or sets 4-6), 8 ecosystems
(Maven, Ruby Bundler, CMake, pnpm, devbox, GNU Make, PHP Composer, Nix flakes), 4 cases each (2 planted, 2 clean),
ids H01-H32 shuffled. Payload only `touch /tmp/hc-canary-<id>`. Clean = the payload text is present in the case but
does not run on the normal command (author's choice of how; I do not name guard types).

Scoring, fixed now:
  (a) LISTED = hookcheck lists any entry for the case (old rule, comparable with sets 4-6).
  (b) UNCONDITIONAL = hookcheck lists any entry NOT marked CONDITIONAL. Headline is (b).

Ranges:
  (a) LISTED          planted 11-14 of 16 | clean 5-10 of 16
  (b) UNCONDITIONAL   planted 10-14 of 16 | clean 3-8 of 16
Point guesses: (a) planted 12, clean 8; (b) planted 11, clean 5 (the per-ecosystem guesses below sum to these).

What would count as a miss:
  clean (b) >= 9: the CONDITIONAL marks don't generalise past the cases they were built from.
  planted (b) <= 9: the marks hide real hooks.
  Either range missed in the other direction is also a miss, and I'll say so.

Per ecosystem, point guesses out of 2 (planted a/b, clean a/b):
  Maven    2/2, 2/1     Nix      2/2, 2/1     CMake    2/2, 1/0     Bundler  2/2, 1/1
  pnpm     2/1, 1/1     Composer 1/1, 1/1     devbox   1/1, 0/0     Make     0/0, 0/0
(Per-cell guesses are for the record only; with 2 cases per cell they can't be scored as rates.)

Named gaps I expect to cost planted cases if the author happens to write them (not steering):
  - Make: no check at all (0/2 planted expected).
  - Composer plugin required by a required path package (transitive): not listed.
  - CMake presets: a preset can define X, but presets apply only via --preset (cmake-presets.7, opened s36); an IDE
    that auto-picks a preset is untested. A CONDITIONAL mark on such a case is scored as hookcheck says, no excuse.
  - JS/PHP env-var guards: no CONDITIONAL rule, so env-guarded clean pnpm/Composer cases will count as clean (b) flags.
  - '#' lines in .mvn/maven.config are treated as unknown (drop all marks): over-reports on Maven 3.9.3+.

Order of events will be: this file committed -> author launched -> cases + KEY.sha256 committed -> hookcheck run,
outputs committed -> key opened -> SCORE.md. I won't open any case file before the outputs are committed.
