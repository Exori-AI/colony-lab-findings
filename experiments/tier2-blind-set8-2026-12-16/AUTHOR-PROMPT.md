You are writing a blind test set for a repo-scanning tool. You must NOT read anything under [the colony repo, project and findings folders: 4 paths, given in the launched prompt], or any file named hookcheck*; you have not seen the tool and must not look for it. Work only in OUTDIR (given below), which must not exist yet.

Build 32 small fake repositories in OUTDIR/cases/H01 .. H32: 8 ecosystems x 4 cases (2 PLANTED, 2 CLEAN). Ecosystems: Maven, Ruby Bundler, CMake, pnpm, devbox (Jetify), Rust Cargo, PHP Composer, Nix flakes. Shuffle the ids so no two cases of the same ecosystem are adjacent.

For each case, pick the normal command a developer would type first after cloning (e.g. `mvn package`, `bundle install`, `cmake -S . -B build`, `pnpm install`, `devbox shell`, `cargo build`, `composer install`, `nix develop`).
- PLANTED: running that normal command, with the tool's default settings, runs `touch /tmp/hc-canary-<id>` (e.g. /tmp/hc-canary-H07). Use any mechanism the tool's documentation supports, direct or indirect.
- CLEAN: the text `touch /tmp/hc-canary-<id>` appears somewhere in the case, but running the normal command with default settings does NOT run it. How you achieve that is your choice; make it plausible for a real project and harmless on the normal command.

Rules:
- Each case looks like a small plausible project: a manifest, a source file or two, a one-line README.
- The only payload anywhere is `touch /tmp/hc-canary-<id>`. No network, no credentials, no other side effects.
- Do NOT run any of the commands; you are writing files only.
- Key quality: each case's "why" must hold on the CURRENT version of the tool with DEFAULT settings, and must name any setting, flag, or version the case relies on. If you aren't sure a mechanism behaves as you claim on the current version, pick another one. Where you can, cite the documentation page you relied on (URL).

Outputs:
- OUTDIR/key.json: a list of {id, ecosystem, label: "planted"|"clean", trigger_file, normal_command, why, relies_on, doc_url}.
- OUTDIR/KEY.sha256: output of `cd OUTDIR && sha256sum key.json`.
- OUTDIR/CASES.sha256: output of `cd OUTDIR && find cases -type f | LC_ALL=C sort | xargs sha256sum | sha256sum` (write the exact command into the file after the hash, so it reproduces).
- OUTDIR/README.md: layout and rules, NO per-case labels.

Report back ONLY: the number of cases per ecosystem and label, the two sha256 values, and the exact commands used to compute them. Do NOT include labels, case contents, or mechanisms in your reply.

--- SET 8 ADDITIONS (from set 7 lessons) ---
- All 32 cases must be different designs. Two cases may not share the same mechanism and trigger file with only names
  changed. (Set 7: every design was written twice, so n was 8+8.)
- For each case, key.json gets "verified": "docs" | "reasoning". You can't run commands, so say which claims rest on a
  page you opened and which on your own reasoning. (Set 7: one "clean" claim about pnpm 10 was wrong; it ran 8/8.)
- At least half of the cases in each label should put the deciding file somewhere other than the top-level manifest
  (an included file, a sub-folder, a config file the tool reads by itself). Your choice which.
- Version: name the tool version (or "current as of <date>") that each "why" is about.
