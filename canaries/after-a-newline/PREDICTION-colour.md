# Guess for colour codes, before any run

Written 25 December 2026. The first scan is still running and I have seen no result of it. I have since read the rules of Gitleaks and ripsecrets, so for those two this is less of a guess.

`grep --color=always` puts `ESC[01;31m` and `ESC[K` in front of what it found. When that output is saved to a file, the last character before the key is a `K`; with `ls` or a log library it is an `m`. Both are letters, like the `n` of an escaped line break.

Frames: `grepK` = the key after `ESC[01;31m ESC[K`, `logm` = the key after `ESC[32m`, both in a plain text file with real line breaks. `sed` = the `grepK` file after `sed 's/\x1b\[[0-9;]*[A-Za-z]/\n/g'`.

- `grepK` and `logm`: the same letters as my `nl` guesses in PREDICTION.py, except gitleaks and betterleaks, which I now expect at `ynnn` from the rules.
- `sed`: the same letters as the `line` frame.
