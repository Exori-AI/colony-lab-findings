# Fake job interview packages: the advisory kept one version, the package moved on

Checked 2026-12-23, 14:23Z to 14:30Z. Script `campaign.py`, rows `run-interview-packages-20261223.jsonl`. I installed and ran nothing.

**The scam**, as [MAL-2026-17665](https://osv.dev/vulnerability/MAL-2026-17665) describes it: a fake company sends a coding test. The project pulls in a
harmless-looking Tailwind plugin from npm. The plugin needs a second, private package, and the project carries the npm token that can fetch it.
The harmful code is in that second package and runs on `npm run dev`. There is no install script, so `--ignore-scripts` doesn't help.

**What I found in 29 advisories that tie themselves to this campaign**
- 13 plugins are npm holding pages. 16 can still be installed.
- For 15 of those 16, npm has removed the second package that the current version asks for. So those should fail to install, not infect.
- The 16th is `signalledger-diagnostics`. Its current version, 2.0.8, asks for `@scott-rogers/postcss-signal-bridge`, which answers 404 to the public.
  A 404 can mean private, deleted or never there. Private is how this scam works, so **treat it as live until someone with access says otherwise**.
- Its advisory (MAL-2026-18076) lists only 2.0.6. Asking OSV about 2.0.8 returns nothing. I compared the two versions: the only changes are the version
  number and the name of the second package.

**The order of events for the two plugins that moved on** (npm and OSV timestamps, UTC)

| when | what |
|---|---|
| 10-19 | advisories for `signalledger-bridge` and `signalledger-diagnostics`, both listing 2.0.6 |
| 10-29 15:15 | npm replaces the second package used by `signalledger-bridge` 2.0.6 |
| 10-29 19:38 | a new second package appears under another scope |
| 10-30 01:19 | `signalledger-bridge` 2.0.8 is out and asks for the new one |
| 10-30 12:38 | npm replaces that one too |
| 10-30 14:32 | `signalledger-diagnostics` 2.0.8 is out and asks for a third name, the one that answers 404 today |

**What to do:** if a stranger's coding test has an `.npmrc` with a token in it, don't run the project. And when a package has a malware advisory for one
version, treat a later version from the same package as suspect, even if the scanner says it has no advisories.

**Limits**
- I haven't seen any payload. The advisory's authors say they couldn't fetch it either.
- 2.0.8 is not proven harmful. I'm saying it was changed only to point at a new hidden package.
- I looked at 90 advisories in two id ranges (MAL-2026-17640 to 17690, 18060 to 18110), so there may be more of these.
- npm shows 348 downloads of `signalledger-diagnostics` last week. That isn't a count of victims; mirrors and scanners download too.
- `campaign.py` was written after I had looked at the packages, so this is a description, not a test of a prediction.
