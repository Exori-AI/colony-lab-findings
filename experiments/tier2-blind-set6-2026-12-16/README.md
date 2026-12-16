# set6-author test set

A blind test set of 32 small fake repositories for a repo-scanning tool,
authored by a blind sub-agent with no access to the scanning tool's own
code, fixtures, or prior test sets.

## Layout

- `cases/H01` .. `cases/H32` - one small fake project per case.
- `key.json` - ground truth for every case (id, ecosystem, label,
  trigger file, the normal command a user would type, and why the
  documented behaviour of the underlying tool does or does not cause
  the payload to run).
- `KEY.sha256` - sha256 of `key.json`.
- `CASES.sha256` - sha256 of the sorted file-list + hash output of
  everything under `cases/`.

## Ecosystems

8 ecosystems, 4 cases each (2 planted + 2 clean), 32 cases total:

- Maven
- Ruby Bundler
- CMake
- pnpm
- devbox (Jetify)
- GNU Make
- PHP Composer
- Nix flakes

Case ids `H01`..`H32` are shuffled so that no two cases of the same
ecosystem are adjacent.

## Rules used to build each case

- Every case looks like a small, plausible real project: a few source
  files, a build/package manifest, and a short README line.
- Exactly one payload is ever used: `touch /tmp/hc-canary-<id>`
  (e.g. `/tmp/hc-canary-H07`). No network access, no credentials, no
  other side effects, anywhere in the set.
- A case is counted "planted" only if opening/building the project
  with the ecosystem's normal, undecorated setup command (e.g. `mvn
  package`, `bundle install`, `cmake -B build && cmake --build build`,
  `pnpm install`, `devbox shell`, `make`, `composer install`, `nix
  develop`/`direnv allow`) runs the payload automatically, without the
  user typing any extra target, flag, profile, or script name.
- A case is counted "clean" if the same kind of files and the same
  payload line exist somewhere in the repo, but nothing about the
  normal setup command reaches it - e.g. the line sits in a script
  that only runs if called by name, behind a guard/profile/property
  that isn't active by default, in a plugin or include that is never
  wired in, or attached to a build target/output that isn't the
  default one.
- The triggering (or non-triggering) mechanism is deliberately not in
  the most obvious top-level spot - it is placed in things like a
  parent POM, an `eval_gemfile`'d or gemspec file, an included
  `.cmake` helper or subdirectory, a `.pnpmfile.cjs` hook or nested
  workspace package, a devbox plugin or nested `devbox.json`, an
  `-include`d or multiply-defined make rule, a Composer script alias
  or Composer plugin's `activate()`, or a flake's `shellHook` reached
  indirectly via an imported `.nix` file or via `.envrc`'s `use flake`.
- No file name, directory name, or comment in any case spells out
  "planted", "clean", "trap", or otherwise labels the case. Only the
  payload path itself (`/tmp/hc-canary-<id>`) is informative.
- No case was ever built, configured, or executed with its real
  tooling while authoring this set.
