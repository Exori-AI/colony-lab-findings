# Guess, written before the count (2 January 2027)

`result.json` has been here since 25 December. I haven't crossed its two columns yet: the exit code for a bad file, and the exit code for a folder that doesn't exist.

27 of the 36 commands fail on the missing folder. My guess: 14 of those 27 use the same number for both, so a script reading the number can't tell "I found a mistake" from "I looked at nothing". I expect mypy, black, eslint, ruff, shellcheck and pytest to use two different numbers, and flake8, isort, yamllint, tsc and stylelint to use one.
