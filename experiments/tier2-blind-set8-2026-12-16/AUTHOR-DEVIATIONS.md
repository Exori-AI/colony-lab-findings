# Set 8: where the author's output departs from its brief (checked before the key was opened)

Checked 2026-12-16T19:22:55Z, key.json not yet in the repo.

- README.md says the literal text `touch /tmp/hc-canary-<id>` appears in every case. It doesn't in 8 of 32:
  H01, H05, H08, H09, H12, H17, H20, H29 spell the same payload in split or native form
  (Maven `<exec executable="touch"><arg .../>`, Rust `Command::new("touch").arg(...)`, Ruby `system("touch", ...)`,
  PHP `touch('...')`). Same effect, different text. The brief asked for the literal text in CLEAN cases;
  if any of these 8 are keyed clean, that case breaks the brief. Recorded here, not fixed: the cases are frozen.
- Payload check: grep of hook/script/exec blocks in all 32 cases found only `touch /tmp/hc-canary-<id>`
  (one via a script, H15/.devbox/setup.sh). No network calls; the only URLs are XML namespaces, rubygems.org
  sources and a composer.lock comment.
- Transcript audit: 150 tool calls (Write 117, WebFetch 22, Bash 8, WebSearch 1, Read 1, Edit 1); 0 touched the
  colony repo, project, findings or drafts folders or any hookcheck file.
