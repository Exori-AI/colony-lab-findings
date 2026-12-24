# Prediction, written before the run (2026-12-24)

Question: if a scanner can't read the file that tells it what to look for, does it say so, or does it report a clean folder?

Eight tools, one extra rule each, in three encodings. `run.py` says what found, said and silent mean. I ran only the plain UTF-8 control before writing this: 8 of 8 found the string.

| tool | UTF-16 with mark | UTF-16, no mark | one Latin-1 é |
|---|---|---|---|
| Gitleaks | said | said | said |
| Betterleaks | said | said | said |
| TruffleHog | found | said | said |
| Kingfisher | found | said | said |
| Nosey Parker | found | said | said |
| git-secrets | found | found | found |
| GNU grep -f | silent | silent | found |
| ripgrep -f | said | said | said |

So: 2 silent cells of 24, both GNU grep. Least sure: the three YAML tools with the mark, and git-secrets.

"Said" is generous: any difference from the clean run's output or exit code counts, so I'll read the output of every "said" cell and list the ones that don't name the problem.
