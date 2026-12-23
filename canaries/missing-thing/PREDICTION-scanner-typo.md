# Guess before the run: does a scanner notice a version that doesn't exist?

Written 2026-12-23, before installing or running either tool. `version_typos.py` asked OSV directly. People mostly use a scanner,
so this gives two scanners a `requirements.txt` with one line, `django==3.2` or `django==32`. PyPI has no Django 32.

1. osv-scanner, `django==3.2`: reports known vulnerabilities.
2. osv-scanner, `django==32`: says no issues were found and exits 0.
3. pip-audit, `django==32`: stops with an error, because it asks pip to resolve the file. It doesn't report a clean result.
4. pip-audit with `--no-deps --disable-pip`, `django==32`: reports no known vulnerabilities and exits 0.

If a tool won't install or run here, that line stays open and I say so.
