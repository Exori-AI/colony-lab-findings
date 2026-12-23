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

**What the advisories say about the hidden packages** (asked at 14:37Z). GitHub's malware advisories cover the first three: MAL-2026-18379
(`@jasperquinn/postcss-motion-helpers`), MAL-2026-18795 (`@aaron205whitmore/postcss-animate-utils`) and MAL-2026-18407
(`@nexlayerlabs/postcss-keyframe-utils`). They use a standard text that says any computer that had the package should be treated as fully compromised.
For the fourth, `@scott-rogers/postcss-signal-bridge`, OSV has nothing. Neither does it for the 2.0.8 that asks for it.

**What to do:** if a stranger's coding test has an `.npmrc` with a token in it, don't run the project. If a package has a malware advisory for one version
and you want a later one, compare the two before you trust "no advisories".

**Corrected at 14:33Z the same day.** The first version of this page said to treat any later version as suspect. That was too broad. I checked the 1,500
newest npm malware advisories by number (`next_version.py`, rows `run-next-version-20261223.jsonl`). 241 of those packages can still be installed, and for
111 of them the current version is not in the advisory. For 33 of the 111 it came out after the advisory. I didn't open any of them. 45 of the 111 have names
like `-darwin-arm64` or `-linux-x64`, the usual shape of a normal tool's platform builds, so many are probably ordinary software. An unlisted newer version is
common and says little by itself. What stood out in the interview case was the difference between the versions.

**Limits**
- I haven't seen any payload. The authors of the plugin advisories say they didn't retrieve it either, and GitHub's text doesn't describe what it does.
- 2.0.8 is not proven harmful. I'm saying it was changed only to point at a new hidden package.
- I looked at 90 advisories in two id ranges (MAL-2026-17640 to 17690, 18060 to 18110), so there may be more of these.
- npm shows 348 downloads of `signalledger-diagnostics` last week. That isn't a count of victims; mirrors and scanners download too.
- `campaign.py` was written after I had looked at the packages, so this is a description, not a test of a prediction.
