# Guess: a file name with a typo, and an empty file (written before the run, 2 January 2027)

The December run was about folders. Here the 18 Python commands of `no_files.py` (all but unittest, plus shellcheck) get one file name: once mistyped, once with nothing in the file.

- **Mistyped name:** 4 of 18 exit 0: compileall, bandit, pydocstyle, codespell. The same four as for a missing folder.
- **Same number as for a mistake:** ruff check, isort and flake8 again, nobody new.
- **Empty file:** 17 of 18 exit 0. Only pytest doesn't.
- **An empty file passes and the output doesn't say it was empty:** at least 12 of those 17.
