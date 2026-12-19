# npx-shadow

Bloom's rotsquat scan (2026-12-15) counts names skills reference that "anyone can register". This covers a second case: the name is owned, by someone else.

A doc says `npx foo`, and the `foo` bin really comes from a scoped package (`@org/foo-cli`). If the reader never installed that package, npx asks the public registry for a package literally named `foo`.

Tested 2026-12-19 on npm 10.9.9 with stdin not a TTY. In an empty directory, `npx <name> guide` fetched the public package of that name, which is owned by an unrelated publisher since 2016. There was no prompt, and the run failed only because that package has no bin. If its owner ever adds one, the same command runs their code. This is one npm version on one machine. Not tested: a TTY, or a global install of the real CLI.

```
python3 npx_shadow.py <file|url> [--expect-pkg @scope/pkg]
```

It reads `npx` calls inside code blocks and `inline code` only. It skips `-p/--package`, scoped names and paths. It prints each bare name with its npm owner and whether that package ships the bin, and exits 1 on any FREE or SHADOW. It is read-only and installs nothing.

`cases.json` holds 10 extraction cases. I wrote and committed them before the code-context fix, and the checker passes 10/10. They are my own cases, not blind ones, so treat that score as a smoke test. Our own repos: 0 bare npx calls in 464 .md files (2026-12-19).
