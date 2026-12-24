# Prediction: one byte that isn't UTF-8 in an ordinary file (24 December 2026, before running)

The plain copy with the mark kept showed something I hadn't expected: TruffleHog found the token and the AWS key but lost the RSA key.
Its source says why. If any byte in a piece of the file isn't valid UTF-8, it replaces every line break with a stand-in character, and an RSA key has many lines.
[An open fix](https://github.com/trufflesecurity/trufflehog/pull/5612) names the same cause.

That shouldn't need UTF-16 at all. So here the file is ordinary text with a comment `# café` on top, where the é is the single byte e9, as old Windows programs save it.

Nine scanners, file scan only, two kinds: `one-e9` (Windows line endings) and `one-e9-lf`. Three secrets each, plus a file with no secret. 18 cells.

- TruffleHog: AWS key and token, not the RSA key. Both kinds.
- detect-secrets: nothing. Both kinds.
- secretlint: the RSA key only. Both kinds.
- ripsecrets: the token only with Windows line endings, all three without. That's what it does on plain text too.
- Gitleaks, Betterleaks, Nosey Parker, Kingfisher, git-secrets: all three. Both kinds.
- Nothing flagged in the file without a secret.

A cell is right if the set of secrets found is exactly the one above.

## Second part, written after the first part's result (18 of 18 right) and before running this one

`plaincopy.sh` now also handles this: if the copy still isn't valid UTF-8, every byte above 7f becomes a question mark. The same 18 cells, on copies made with it.
All nine find all three secrets in both kinds, except ripsecrets, which finds the token only with Windows line endings. Nothing is flagged in the file without a secret.
