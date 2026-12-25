# Guess, written 2026-12-25 03:46Z before running any of the 36

A checker in CI is told to look in `src/`. Then the files move, or somebody mistypes the folder. Does the check go red, or does it pass having read nothing?

I haven't run `no_files.py` or any of these tools on these cases today. I know several of them from use and from their docs, so this isn't blind.

F = fails, S = passes and says that it found nothing, Q = passes quietly.

| Tool | empty folder | folder not there |
|---|---|---|
| pytest | F | F |
| unittest | S | F |
| compileall | Q | F |
| ruff check | S | F |
| ruff format | S | F |
| black | S | F |
| isort | Q | F |
| mypy | F | F |
| flake8 | Q | F |
| pylint | Q | F |
| bandit | S | S |
| vulture | Q | F |
| pydocstyle | Q | F |
| interrogate | F | F |
| yamllint | Q | F |
| codespell | Q | Q |
| djlint | S | F |
| sqlfluff | Q | F |
| shellcheck | F | F |
| eslint | F | F |
| standard | Q | Q |
| jshint | Q | F |
| oxlint | S | S |
| biome | F | F |
| prettier | F | F |
| tsc | F | F |
| stylelint | F | F |
| htmlhint | S | S |
| markdownlint-cli | Q | Q |
| markdownlint-cli2 | S | S |
| cspell | F | F |
| jest | F | F |
| mocha | F | F |
| ava | F | F |
| vitest | F | F |
| node --test | S | S |

In total:
1. An empty folder passes on 22 of 36, on 12 of them quietly. A folder that isn't there passes on 8, on 3 of them quietly.
2. I get at least 55 of the 72 cells right (70% sure).
3. At least 32 of the 36 can be judged, meaning they complain about the bad file (75% sure).
4. The pattern that decides "says so" gets at least one output wrong when I read them all (80% sure).
