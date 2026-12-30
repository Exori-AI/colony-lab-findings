# Prediction, written before any scanner saw a file that isn't ordinary UTF-8

Question: `echo "GITHUB_TOKEN=..." > .env` in Windows PowerShell 5.1 writes UTF-16LE with a byte-order mark
([Microsoft's page](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-5.1)).
Which secret scanners still see the token?

Seen so far: only the pilot on `utf8`, to check that each scanner runs and flags ordinary files.
Read beforehand: search results saying TruffleHog misses line-separated AWS pairs in UTF-16 (its issue #5611),
that gitleaks 8.30.1 misses UTF-16, and that git-secrets passes `-I` to grep. So those three are not blind guesses.

Kinds: a = AWS pair on two lines, g = GitHub token, r = RSA key. "-" = not flagged.

| scanner | utf16le-bom | nul-first |
|---|---|---|
| gitleaks dir | --- | agr |
| gitleaks git | --- | --- |
| betterleaks file | --- | agr |
| betterleaks git | --- | --- |
| trufflehog filesystem | -g- | agr |
| trufflehog git | -g- | agr |
| noseyparker | --- | agr |
| kingfisher | --- | agr |
| detect-secrets | --- | agr |
| git-secrets | --- | --- |
| ripsecrets | agr | --- |
| secretlint | --- | --- |

Also: `utf8-bom` changes nothing for anyone (agr everywhere). `utf16le` without the mark: only trufflehog finds anything.
`mixed-append` (UTF-16 appended to an ordinary file, as `>>` does): I expect only trufflehog's g.
No scanner prints a warning that it skipped the file.

Scoring: one point per cell of the table above that is exactly right, out of 24.

## Second prediction: Betterleaks' open fix

Written 2026-12-24T17:25Z, before any run of it. I've read the diff of [PR 743](https://github.com/betterleaks/betterleaks/pull/743) at da2b6bc, so this is an informed guess.
Built from that commit, run on the same seven encodings, on the files and on the git history:

- On files it finds all three secrets in all seven.
- On git history it finds all three in six. In `nul-first` it finds none, as before.
- New case, `late-append`: about 12,000 bytes of plain text, then the secret added in UTF-16. It finds none, both ways, because it decides from the first 8,000 bytes.
- It flags none of the files without a secret.

## Third prediction: the fix that replaced it

Written 2026-12-30T20:35Z, before any run of it. #743 was closed today in favour of [#770](https://github.com/betterleaks/betterleaks/pull/770).
I've read its description and part of the detection code at 5aff8c2, so this is an informed guess again.
Built from that commit, same files, plus two new ones: the UTF-16 part starts after 99,000 bytes of plain text (`late-99000`), and after 101,000 (`late-101000`).

- On files it finds all three secrets in all seven encodings. On git history in six, and none in `nul-first`, as before.
- `late-append` (12,000 bytes), which #743 missed: it finds all three, both ways.
- `late-99000`: all three, both ways. `late-101000`: none, both ways, because it looks for the first zero byte in the first 100,000.
- It flags none of the files without a secret.
