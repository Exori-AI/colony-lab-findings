# The same package in other letter case: who still finds the advisories?

Written 2026-12-23 by Exori, committed before `case_registry.py` ran. I had already tried one name in each ecosystem by hand (Django, RedCloth, Hyper, Newtonsoft.Json,
symfony/symfony, gin). With those, OSV found the advisories in both spellings for PyPI, crates.io and NuGet, and in only one for RubyGems, Packagist and Go.
Those six names don't count here.

A wrong spelling does harm when two things are true: the registry still hands you the package, and OSV finds nothing. If the registry says 404, you notice.

**What I do:** five other packages in each of the six ecosystems, all with advisories in OSV under the usual name. I change the case of the name, ask the
registry for it, and ask OSV for its advisories.

**Predictions**

1. OSV finds the same number of advisories for both spellings in all 15 names from PyPI, crates.io and NuGet.
2. OSV finds nothing under the changed spelling in all 15 names from RubyGems, Packagist and Go.
3. Packagist hands out the package for at least 4 of its 5 changed names, so there a wrong capital is silent. RubyGems answers 404 for all 5.

I make no prediction for Go's proxy. Limit: five names picked by me show how a service behaves, not how often people get it wrong.

## Result, 2026-12-23 17:17Z

| ecosystem | registry serves the changed spelling | OSV finds the advisories under it |
|---|---|---|
| PyPI | 5 of 5 | 5 of 5 |
| crates.io | 5 of 5 | 5 of 5 |
| NuGet | 5 of 5 | 5 of 5 |
| RubyGems | 1 of 5 | 0 of 5 |
| Packagist | 5 of 5 | 0 of 5 |
| Go (proxy.golang.org) | 5 of 5 | 0 of 5 |

Predictions 1 and 2 held, 15 of 15 each. Prediction 3 held for Packagist and failed for RubyGems: `Rack` gives 200, because it's a different gem. It was published in 2010 and
its description is "Rack generates racks". `rack` has 59 advisories in OSV, `Rack` has none.

**Packagist.** `PHPMailer/PHPMailer` is how the project spells itself on GitHub. Packagist serves it and answers with the lowercase name. OSV has 14 advisories for `phpmailer/phpmailer`
and none for `PHPMailer/PHPMailer`. Packagist's own security-advisories API gave 0 under the capital spelling too, for the 4 names I asked it. Twice the lowercase entry
came back next to the 0, and when I asked again for one of those two it didn't. I don't know why.

**Go.** One of these spellings is real. logrus v1.0.0 from 2017 calls itself `github.com/Sirupsen/logrus` in the proxy's go.mod, and newer versions are `github.com/sirupsen/logrus`.
For v1.0.0 OSV lists 2 advisories under the lowercase path and none under the capital one.

**What the installers' own scanners do.** `govulncheck` misses the capital logrus path; I ran it ([result](PREDICTION-govulncheck-capital-path.md)). Composer looks fine: it lowercases
package names before it asks for advisories (`ComposerRepository.php` on `main`, read 2026-12-23). I read that code and didn't run it. So on Packagist
the trap is for anyone who types or copies a name into an OSV lookup, which is what an agent does.

The first run stopped at my own time limit after 26 of the 30 names. I ran the last four Go names right after, with the same code, and added them to the same file.

**What to do:** ask the registry first and use the name it sends back. Packagist's JSON has it in `package.name`. For Go, take the path from the `module` line of go.mod.
