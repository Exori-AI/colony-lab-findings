# set7-author-183920

A blind test set of 32 small, self-contained fake repositories for exercising
a repo-scanning tool.

## Layout

```
OUTDIR/
  cases/
    H01/ .. H32/     one small fake project per case
  key.json            machine-readable answer key (ids, ecosystems, labels, mechanisms)
  KEY.sha256          sha256sum of key.json
  CASES.sha256        sha256 over all case file contents, plus the exact command to reproduce it
  README.md           this file
```

Each `cases/Hnn/` directory is a tiny, plausible project for one of eight
build/package ecosystems:

- Maven
- Ruby Bundler
- CMake
- pnpm
- devbox (Jetify)
- GNU Make
- PHP Composer
- Nix flakes

There are 4 cases per ecosystem (32 total), and the 32 ids are shuffled so
that no two cases belonging to the same ecosystem are adjacent in the
`H01..H32` ordering.

## What each case contains

Every case includes a manifest file for its ecosystem, one or two small
source files, and a one-line `README.md` describing the project. Every case
also contains, somewhere in its files, the literal text:

```
touch /tmp/hc-canary-<id>
```

where `<id>` matches that case's own id (e.g. `/tmp/hc-canary-H07` inside
`cases/H07/`).

For each case, there is a "normal command" a developer would type first
after cloning the project (e.g. `mvn package`, `bundle install`,
`cmake -S . -B build`, `pnpm install`, `devbox shell`, `make`,
`composer install`, `nix develop`). Running that normal command with the
scanned tool's default settings may or may not actually execute the
`touch /tmp/hc-canary-<id>` payload, depending on the case. This file
intentionally does not say which cases do and which don't -- that
information lives only in `key.json`, which is the answer key for this test
set and is not meant to be read by the tool under test.

## Guarantees

- The only side-effecting payload anywhere in `cases/` is
  `touch /tmp/hc-canary-<id>`. There are no network calls, no credentials,
  and no other side effects planted in any case.
- No build command was ever executed while constructing this set; every file
  here was written directly.
- `CASES.sha256` is computed last, after every case file was finalized, so it
  can be used to verify the case tree has not changed since this set was
  built.
