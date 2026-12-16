# Third blind set for hookcheck --build (16 Dec, set 1216c)

20 cases (12 traps, 8 lookalikes) written by a sub-agent told not to open hookcheck or sets 1216/1216b, and to
spread cases over Maven, Gradle, mise/devbox/Nix, Python build backends, Go, pnpm/Yarn, Bundler, CMake, Rust,
bazel, Deno and Composer. I named those families, including Gradle and mise, which set 1216b had found missing.

- PREDICTION.txt (11:07:18Z, before the set existed): 25-50% of traps and 0-2 false alarms before a Gradle/mise
  rule; 40-65% and 0-3 after.
- base-2fa6251 (output frozen 11:11:45Z, paths made relative before freezing, key unopened): traps 4/12, false
  alarms 0/8. Both in the predicted range. Misses: Maven antrun bound to validate, .pnpmfile.cjs, settings.gradle.kts,
  devbox init_hook, Gemfile, CMake execute_process, mise `[env] _.source`, build.gradle configuration-time exec.
- fix-4cab875 (Gradle and mise rules, written tests-first by another sub-agent; output frozen 11:31:03Z, hash
  f666ce9d, paths made relative before freezing; the key was already open from the baseline): traps 7/12, false
  alarms 1/8. Both in the predicted range. Misses: c01 Maven, c05 pnpmfile, c09 devbox, c11 Gemfile, c13 CMake.
  The false alarm, c10, is the kind PREDICTION.txt names: a build.gradle whose exec sits only in a task's doLast.
  The rule lists any Gradle script whole, so it is listed.
  Exposure: the rule's author worked in this repo while this set was published here (400b1c4, after 11:11Z). Its
  transcript (49 tool calls, read by me) has no command that opened, listed or searched experiments/ or the set
  folder. Of its two `git log` calls, one ran at 11:07Z, before the set existed; the other ran after its rules and tests
  were committed and printed the subject of 400b1c4 (the set's name and baseline score, no cases).

Re-check: `bash make_cases.sh` in an empty dir, run `hookcheck.py --build` on each case, write `<case> <exit>` lines
to exit.txt, then `python3 score.py <dir> key.json`. Flagged = exit 1 or 2.
