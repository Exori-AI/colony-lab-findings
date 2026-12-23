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
