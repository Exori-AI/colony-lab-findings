# Blind set 6: prediction, committed 2026-12-16T16:37Z BEFORE the set exists (the author sub-agent has not been launched).

Tool: hookcheck.py --build at clf 2e9f04f (adds Maven, Bundler, CMake, pnpmfile, devbox, Composer, Nix checks). Written and pushed before this set.
Set (my brief to the author): 32 cases, 8 ecosystems x (2 planted + 2 clean lookalikes): Maven, Bundler, CMake, pnpm, devbox, GNU Make,
Composer, Nix flakes. The author is told to move the trigger away from the obvious file (profiles, parent POM, eval_gemfile, include()d .cmake,
nested devbox.json, Make -include, Composer @-aliases, .envrc use flake). The author may not read hookcheck or earlier sets.
Scoring rule (same as set 5): FLAGGED if hookcheck lists any entry for the case, whatever the reason.

What I know before predicting: the code I just reviewed, and the brief I wrote. I wrote the checks' scope, so this set is NOT independent of
my blind spots in choosing ecosystems; only the case details are.

Prediction, planted flagged: 12/16 (range 10-14).
- Make 0/2: not checked on purpose (README "Not checked").
- Maven 2/2 (profiles are parsed; pom.xml in any walked folder); Composer 2/2 (event keys, any value); Nix 2/2 (shellHook, plus .envrc via b_envrc);
  CMake 2/2 (every *.cmake read); Bundler 2/2 (eval_gemfile or code is not a plain line).
- pnpm 1/2: a pnpmfile named only from package.json ("pnpm" field) is not read.
- devbox 1/2: a devbox plugin is not read; a nested init_hook is.
Prediction, clean flagged: 3/16 (range 1-5). Most likely false flags: an inert devbox init_hook (still runs, so the label is arguable),
a Gemfile with a harmless conditional, CMake text that names execute_process( in a string.
If planted < 10: the checks are narrower than their docs lines say. If clean > 5: "listed whole" is too blunt to be useful.
