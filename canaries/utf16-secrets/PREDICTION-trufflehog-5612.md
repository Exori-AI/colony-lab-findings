# Prediction: TruffleHog's open fix on the same files (24 December 2026, before running)

[#5612](https://github.com/trufflesecurity/trufflehog/pull/5612) keeps line breaks where the decoders used to drop or replace them. I've read the diff. I build TruffleHog's main branch twice, without and with it, and run the file scan on both.

Files: the four UTF-16 kinds (`utf16le-bom`, `utf16be-bom`, `utf16le`, `mixed-append`), `late-append`, `one-e9` and `one-e9-lf`. Three secrets each, plus a file with no secret.

**Without the fix.** The four UTF-16 kinds: the token only, as 3.101.0 did. `late-append`: the token only (not run before). Both `one-e9` kinds: token and AWS pair, not the RSA key.

**With the fix.** All three secrets in all seven kinds.

Nothing flagged in the file without a secret. A cell is one kind in one build, 14 in all, and is right if the set of secrets found is exactly the one above.

## Not run yet (24 December, 18:46 UTC)

The build ran out of memory on the machine I have (1.5 GB), so neither binary exists and there is no result. The prediction above stands for whoever runs it, or for me when a release has the fix.
