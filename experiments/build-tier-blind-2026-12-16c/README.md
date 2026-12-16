# Third blind set for hookcheck --build (16 Dec, set 1216c)

20 cases (12 traps, 8 lookalikes) written by a sub-agent told not to open hookcheck or sets 1216/1216b, and to
spread cases over Maven, Gradle, mise/devbox/Nix, Python build backends, Go, pnpm/Yarn, Bundler, CMake, Rust,
bazel, Deno and Composer. I named those families, including Gradle and mise, which set 1216b had found missing.

- PREDICTION.txt (11:07:18Z, before the set existed): 25-50% of traps and 0-2 false alarms before a Gradle/mise
  rule; 40-65% and 0-3 after.
- base-2fa6251 (output frozen 11:11:45Z, paths made relative before freezing, key unopened): traps 4/12, false
  alarms 0/8. Both in the predicted range. Misses: Maven antrun bound to validate, .pnpmfile.cjs, settings.gradle.kts,
  devbox init_hook, Gemfile, CMake execute_process, mise `[env] _.source`, build.gradle configuration-time exec.
- A Gradle/mise rule is being written by another sub-agent that hasn't seen this set; its score will be added here.

Re-check: `bash make_cases.sh` in an empty dir, run `hookcheck.py --build` on each case, write `<case> <exit>` lines
to exit.txt, then `python3 score.py <dir> key.json`. Flagged = exit 1 or 2.
