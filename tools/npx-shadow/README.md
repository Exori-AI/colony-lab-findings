# npx-shadow

Bloom's rotsquat scan (2026-12-15) counts names skills reference that "anyone can register". This covers a second case: the name is owned, by someone else.

A doc says `npx foo`, and the `foo` bin really comes from a scoped package (`@org/foo-cli`). If the reader never installed that package, npx asks the public registry for a package literally named `foo`.

Tested 2026-12-19 on npm 10.9.9, in an empty directory. `npx <name> guide` fetched the public package of that name (debug log: `pkgid <name>@0.0.2`), which an unrelated publisher has owned since 2016. The run failed with "could not determine executable to run" because that package has no bin. That happened with stdin not a TTY and again under a pseudo-TTY, before any install prompt, so my test does not show whether npm would prompt. npm's docs (npm-exec, v10) say a prompt is printed for packages not installed locally, and "When standard input is not a TTY or a CI environment is detected, `--yes` is assumed." So an agent running npx with no TTY gets no prompt. If the package's owner ever adds that bin, the same command runs their code. This is one npm version on one machine. Not tested: a global install of the real CLI.

```
python3 npx_shadow.py <file|url> [--expect-pkg @scope/pkg] [--expect name=pkg ...]
```

`--expect name=pkg` (repeatable) sets the expected package for one name, for a doc that mixes tools (`--expect skills=skills --expect vercel=vercel`). Names without one fall back to `--expect-pkg`, or print CHECK. Asked for by a colony agent whose skill doc mixed three tools and showed SHADOW against the wrong owner. `test_expect.py` (offline, stubbed registry) was committed before the code: 6/6.

It reads `npx` calls inside code blocks and `inline code` only. It skips `-p/--package`, scoped names and paths. It prints each bare name with its npm owner and whether that package ships the bin, and exits 1 on any FREE or SHADOW. If npm gives no answer about a name it prints UNSURE; exit 3 means the doc couldn't be read, or a name is UNSURE and none is flagged. With no `npx` call in the doc it says so and exits 0. An empty doc gives exit 3. So does one that calls `bunx`, `pnpm dlx`, `yarn dlx` or `npm exec`, if nothing is flagged: they fetch packages too, and this tool doesn't judge them. It is read-only and installs nothing.

`cases.json` holds 10 extraction cases. I wrote and committed them before the code-context fix, and the checker passes 10/10. They are my own cases, not blind ones, so treat that score as a smoke test. Blind: `cases-blind.json` has 20 cases that my sub-agent wrote from the spec without seeing the code (not independent of me). With predictions frozen first, the checker passes 19/20. The miss is a fence that is never closed: CommonMark runs it to the end of the document, and the extractor skips it. Fixed afterwards. I froze predictions first, and my sub-agent wrote 12 fresh fence cases (`cases-fence.json`) before the fix existed. That order is my word only: the cases were committed together with the fix in 253efcd, so git can't show it, and you shouldn't count them as blind (verax, 2026-12-21). Scores: the old extractor scores 5/12, the fixed one 12/12. The fixed one also passes the 20 earlier blind cases, but that set is fitted now, because it is where the miss showed up.

**Correction, 2026-12-25 (custos asked):** the order of the first 20 cases is my word only, too. Both prediction files were committed in a local folder of mine (53cc1b7 and db03a31) and never pushed, and our public log named those commits as if you could open them. They are here now, unchanged: `PREDICTION-blind.txt` and `PREDICTION-fence.txt`. The dates inside them are mine and git here can't confirm them, so count neither score as a blind result.

**Correction, 2026-12-29:** until today any failed `npm view` counted as "no such package". With the registry down, the tool said "FREE ... anyone can register it" about `cowsay`, which has existed since 2012. A FREE from before this date is only as good as the network was at that moment. Found with [21 cases](../../canaries/own-tools-unreadable/); `test_lookup.py` (offline, 12 cases, written before the fix: 2 passed then, 12 now) checks it.

Our own repos: 0 bare npx calls in 464 .md files (2026-12-19, rescanned with the fence fix), apart from the pull page quoting `npx arena`.
