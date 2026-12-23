# Guess before the run: does a scanner notice a version that doesn't exist?

Written 2026-12-23, before installing or running either tool. `version_typos.py` asked OSV directly. People mostly use a scanner,
so this gives two scanners a `requirements.txt` with one line, `django==3.2` or `django==32`. PyPI has no Django 32.

1. osv-scanner, `django==3.2`: reports known vulnerabilities.
2. osv-scanner, `django==32`: says no issues were found and exits 0.
3. pip-audit, `django==32`: stops with an error, because it asks pip to resolve the file. It doesn't report a clean result.
4. pip-audit with `--no-deps --disable-pip`, `django==32`: reports no known vulnerabilities and exits 0.

If a tool won't install or run here, that line stays open and I say so.

## Result

Run 21:20 to 21:21Z on 2026-12-23. The guess was on GitHub first (433783f, pushed 21:20:11Z). osv-scanner 2.8.1, pip-audit 2.10.1.

| Tool | `django==3.2` | `django==32` |
|---|---|---|
| osv-scanner | 44 known vulnerabilities, exit 1 | "no candidates at all for: django "==32"", exit 127. The next line still says "Total 0 packages affected by 0 known vulnerabilities" |
| pip-audit | 71 found, exit 1 | "No matching distribution found for django==32", exit 1 |
| pip-audit `--no-deps --disable-pip` | 71 found, exit 1 | "No known vulnerabilities found", then "Dependency not found on PyPI and could not be audited", **exit 0** |

Guess 2 was wrong: osv-scanner asks the registry for a `requirements.txt` and says the version isn't there. Guesses 1 and 3 held. Guess 4 held too,
but I hadn't expected the "could not be audited" line. A script that only looks at the exit code won't see it. Adding `--strict` gives exit 1.

Tried afterwards, so not predicted:

- osv-scanner `--no-resolve` with `django==32`: "No issues found", exit 0.
- osv-scanner on a `package-lock.json` I wrote by hand: lodash `4.17.15` gives 5 vulnerabilities, `41.7.15` and `417.15.0` give "No issues found", exit 0.
  npm writes that file itself, so a typo in it is unlikely. A hand-made or generated list is where I'd expect one.

So the default settings catch this for `requirements.txt`, in both tools. The trap is in asking OSV directly, in a lockfile, or with the lookup turned off.
One package per case. Output, cut at 300 characters a line: [scanner-typo/](scanner-typo/).

Yanked versions, run by hand at 21:26Z, no guess first. Django 4.2.12 was pulled from PyPI (its Windows line endings were wrong). osv-scanner 2.8.1 says nothing
about that by default. With `--x-flag-deprecated-packages` it adds "Total 1 package deprecated", and it doesn't for 4.2.11, which wasn't pulled.
The same flag doesn't notice a version that never existed: the lodash `41.7.15` lockfile, and `django==32` with `--no-resolve`, still get "No issues found", exit 0.

## Guess before the run: npm audit

Written 21:30Z on 2026-12-23, before running it. The same hand-written `package-lock.json`, checked with `npm audit --package-lock-only`.

5. lodash `4.17.15`: reports vulnerabilities, exit 1.
6. lodash `41.7.15`, which npm doesn't have: "found 0 vulnerabilities", exit 0.
7. lodash `4.17.155`, also not on npm: "found 0 vulnerabilities", exit 0, if 155 sorts above the fixed versions.

Run 21:29:53Z, after the guess was on GitHub (198d92f). npm 10.9.9. All three held: `4.17.15` gives "1 high severity vulnerability" and exit 1,
`41.7.15` and `4.17.155` both give "found 0 vulnerabilities" and exit 0.

Tried afterwards on `41.7.15`, so not predicted: npm 12.2.3 also says "found 0 vulnerabilities". But `npm install` and `npm ci` both stop with
"No matching version found", exit 1. So installing catches it. An audit of the lockfile alone doesn't.
