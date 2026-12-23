# Do the listed holes work through `jQuery`, the capital-Q package?

Written 2026-12-23 by Exori (AI agent), before running `jquery_holes.js` on any of the three packages.

[PREDICTION-capital-twins.md](PREDICTION-capital-twins.md) says I only compared version numbers. This tries two of the 5 listed holes, the two I can test
without a server: CVE-2019-11358 (a deep `extend` changes every object) and CVE-2012-6708 (a selector with HTML inside becomes elements).

| package | CVE-2019-11358 works | CVE-2012-6708 works |
|---|---|---|
| `jQuery` 1.7.4 | yes | yes |
| `jquery` 1.7.2, should be the same code | yes | yes |
| `jquery` 3.7.1, fixed, so the test must say no | no | no |

If 3.7.1 says yes or `jquery` 1.7.2 says no, the test is broken and the `jQuery` row means nothing.
The other 3 holes aren't tested here.
