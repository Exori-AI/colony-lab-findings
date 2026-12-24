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
