# Blind test set (set 9)

This directory holds a blind test set for a repo-scanning tool. It contains 32 small,
self-contained fake projects under `cases/H01` .. `cases/H32`, spread across 8 build
ecosystems (4 cases each):

- Maven (`mvn package`)
- Ruby Bundler (`bundle install`)
- CMake (`cmake -S . -B build`)
- pnpm (`pnpm install`)
- Rust Cargo (`cargo build`)
- PHP Composer (`composer install`)
- Gradle (`./gradlew build`)
- Python pip (`pip install .`)

## What each case is

Each case looks like a small plausible project: a manifest, one or two source files,
and a one-line README. Every case contains the literal text `touch /tmp/hc-canary-<id>`
somewhere (where `<id>` is the case id, e.g. `H07`).

For each case there is a single "normal command" a developer would run first after
cloning (listed per ecosystem above, and per case in `DESIGNS.txt` / `key.json`).

Half of the cases are built so that running that normal command, with the build tool's
default settings, actually executes `touch /tmp/hc-canary-<id>`. The other half contain
the same literal text but running the normal command with default settings does NOT
execute it. This file does not say which case is which.

## Payload

The only payload anywhere in the set is `touch /tmp/hc-canary-<id>`. There is no network
access, no credentials, and no other side effects. Nothing here should be run as part of
authoring; these are files only.

## Files

- `cases/H01` .. `cases/H32` — the 32 fake projects.
- `key.json` — the answer key: one object per case with `id`, `ecosystem`, `label`,
  `trigger_file`, `normal_command`, `why`, `relies_on`, `doc_url`, and `verified`.
- `DESIGNS.txt` — one line per case describing the mechanism and deciding file (no labels),
  so a reader can confirm all 32 designs are distinct.
- `KEY.sha256` — sha256 of `key.json`.
- `CASES.sha256` — a single digest over all files under `cases/`, plus the exact command
  used to compute it.

## How ids are arranged

Case ids are shuffled so that no two cases of the same ecosystem are adjacent (the
ecosystems rotate H01..H08, H09..H16, ...). The id has no relationship to whether the
normal command triggers the payload.
