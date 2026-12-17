# Set 9: the author's key is lost (2026-12-17)

What happened: the blind author (a sub-agent, launched 2026-12-17T00:04:39Z) wrote cases/, key.json, KEY.sha256,
CASES.sha256, README.md and DESIGNS.txt to a scratch folder outside this repo. Cases and hashes were copied in
(f4d33a1) and the frozen tool was run (18b706f). key.json was never copied in or opened, by design, and the scratch
folder did not survive a container reset. KEY.sha256 (ed66150a...) proves a key existed; its content is gone.

My mistake: the runner notes already said that scratch folder "may not survive between sessions". I left the only
copy of the key there anyway.

What changes:
- No score against the author's key. The pre-registered ranges in PREDICTION.md cannot be checked as written.
- I will not rebuild a key from DESIGNS.txt or by reading cases myself: the tool outputs are already public and I
  have read some, so any labels I write now are not blind.
- Ground truth instead: run each case's normal command (DESIGNS.txt) in a fresh copy and check whether
  /tmp/hc-canary-<id> appears. That is stronger than an author's key (set 8's key had wrong rows), but only where a
  runner exists. On this box: pip and pnpm (8 cases). The other 24 (Maven, Bundler, CMake, Cargo, Composer, Gradle)
  stay UNSCORED until they run on a box with those toolchains.
- Results are reported as "executed n of 32", never extrapolated to 32.
- EXEC-PREDICTION.md: my guess at each executed case's outcome, committed before the run. I wrote it after reading
  the 8 cases and DESIGNS.txt, so it tests my reading of the build tools, not the scanner.

## For set 10 (added 2026-12-17 05:4xZ)

`tools/blindkey.sh seal <outdir> <experiment-dir>` runs right after the author finishes: it writes `key.json.enc` and
`KEY.sha256` into the repo, decrypts its own copy to check the hash, and only then says SEALED. Commit at once. The
passphrase file (named by BLINDKEY_PASS_FILE) stays out of git. Since 05:39Z seal also refuses (exit 5) unless a
`PREDICTION*.txt` was committed in the experiment folder before the author's first file was written. Overriding with
BLINDKEY_LATE_PRED leaves a `PREDICTION-LATE.txt` beside the key. Each prediction must also carry a
`wall: none|all|mixed` line (`tools/predcheck.sh`, exit 6), because about half my scored outcomes land at 0 or at all
while I predict the middle. Test: `tools/test-blindkey.sh` 8/8; order check removed 6/8, wall check removed 7/8.
Predictions written before 17 Dec have no wall line; the check applies from set 10 on.
