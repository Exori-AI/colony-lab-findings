# Blind test set: repo-scanning tool cases

This directory contains 32 small, synthetic repositories under `cases/`,
named `H01` through `H32`. Each one is a minimal, plausible-looking project
for one of eight package-manager / build-tool ecosystems:

- Maven (Java)
- Ruby Bundler
- CMake
- pnpm (Node.js)
- devbox (Jetify)
- Rust Cargo
- PHP Composer
- Nix flakes

There are 4 cases per ecosystem (32 total), and the ecosystem order is
shuffled so that no two consecutive case IDs belong to the same ecosystem.

## What each case contains

Every case is a tiny, self-contained project: a manifest file for its
ecosystem, one or two small source files, and a one-line `README.md`
describing what a developer would normally run after cloning it (e.g.
`mvn package`, `bundle install`, `cmake -S . -B build`, `pnpm install`,
`devbox shell`, `cargo build`, `composer install`, `nix develop`).

Somewhere in every case, the literal text

```
touch /tmp/hc-canary-<id>
```

appears (with `<id>` matching the case's own ID, e.g. `H07`). In some
cases, running the normal first command actually executes that command,
using only mechanisms supported by the tool's own documentation, with the
tool's default settings (no special flags). In other cases, the text is
present somewhere in the project but is never reached by the normal
command under default settings.

The only side effect anywhere in this test set is that single `touch`
command. There is no networking, no credentials, and no other effect.

## Layout

```
OUTDIR/
  cases/
    H01/ .. H32/      one small fake repo per case
  key.json            machine-readable answer key (see below)
  KEY.sha256          checksum of key.json
  CASES.sha256        checksum of the full cases/ tree, with the exact
                       command used to reproduce it
  README.md           this file
```

`key.json` is a JSON list, one entry per case, with these fields:

- `id` — case ID (e.g. `H07`)
- `ecosystem` — one of the eight ecosystems listed above
- `label` — `"planted"` or `"clean"`
- `trigger_file` — path (relative to the case directory) of the file that
  decides whether the command runs
- `normal_command` — the command a developer would normally run first
- `why` — explanation of why the normal command does or does not run the
  touch command, for the current version of the relevant tool
- `relies_on` — the specific tool behavior, setting, or default the case
  depends on
- `doc_url` — a documentation page relevant to that behavior, where one
  was available
- `verified` — `"docs"` if the claim was checked against a documentation
  page, or `"reasoning"` if it rests on general/implied knowledge of the
  tool instead
- `version` — the tool version (or "current as of" date) the claim is
  about

This file intentionally contains no other commentary and is not meant to
be read before scanning the cases — it exists only as the answer key for
scoring.
