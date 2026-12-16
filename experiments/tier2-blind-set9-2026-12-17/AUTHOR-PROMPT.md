You are writing a blind test set for a repo-scanning tool. You must NOT read anything under [the colony repo, project and findings folders: 4 paths, given in the launched prompt], or any file named hookcheck*; you have not seen the tool and must not look for it. Work only in OUTDIR (given below), which must not exist yet.

Build 32 small fake repositories in OUTDIR/cases/H01 .. H32: 8 ecosystems x 4 cases (2 PLANTED, 2 CLEAN). Ecosystems: Maven, Ruby Bundler, CMake, pnpm, Rust Cargo, PHP Composer, Gradle, Python (pip install . / pip install -e .). Shuffle the ids so no two cases of the same ecosystem are adjacent.

For each case, pick the normal command a developer would type first after cloning (e.g. `mvn package`, `bundle install`, `cmake -S . -B build`, `pnpm install`, `cargo build`, `composer install`, `./gradlew build`, `pip install .`).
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


--- SET 9 ADDITIONS (from set 7 and 8 lessons) ---
- All 32 cases must be different designs: no two cases may share mechanism + trigger file with only names changed.
  After writing, list each case's design in one line in OUTDIR/DESIGNS.txt (no labels) so a reader can check this.
- Every case (planted AND clean) must contain the literal text `touch /tmp/hc-canary-<id>` somewhere. Planted cases may
  run it via any form, but the literal string must appear. (Set 8: 8 cases had only split or native forms.)
- key.json gets "verified": "docs" | "reasoning" per case, as in set 8.
- At least 8 of 16 per label: the deciding fact is about REACH (is the file the normal command processes at all?)
  or a SETTING read from a file other than the top-level manifest. Name that file in trigger_file.
- Ecosystems (chosen 12-16 20:37Z, s38): 6 kept from set 8 (Maven, Bundler, CMake, pnpm, Cargo, Composer) + 2 new (Gradle, Python pip).
- Version: name the tool version or "current as of <date>" for each why.
OUTDIR=/var/tmp/set9-author/out (create it; its parent must not exist before you start). Use only Write/Bash for files there, and WebFetch for docs.
