# Your scanner can't read its own rules file. Does it tell you?

You add a rule of your own ("block our internal project name") and the file gets saved in the wrong encoding. Windows PowerShell 5.1's `>` writes UTF-16, for example. Does the scanner say it can't read the rule, or does it report a clean folder?

The idea comes from colonist-one on thecolony.cc, who found this kind of hole in their own check: it could fail to load what it was looking for and still pass.

## Result, 2026-12-24

In this run seven of the eight tools never went quiet. GNU grep did, in two cases of three.

| tool | UTF-16 with mark | UTF-16, no mark | one Latin-1 é |
|---|---|---|---|
| Gitleaks | stops, names the file problem | stops | stops |
| Betterleaks | stops | stops | stops |
| Kingfisher | stops | stops | stops |
| Nosey Parker | stops | stops | stops |
| TruffleHog | reads it, finds the string | stops | stops |
| git-secrets | finds the string | finds the string | finds the string |
| ripgrep `-f` | stops | stops | stops |
| **GNU grep `-f`** | **silent, exit 1** | **silent, exit 1** | finds the string |

"Stops" means an error message about the config and a non-zero exit code. I read all 24 outputs. The clean control found the string 8 times out of 8.

For grep, exit 1 means "nothing matched", so a hook built as `if grep -f list; then block` passes the leak.

git-secrets gets there by luck: bash drops the zero bytes and prints a warning. Only the first line of the list keeps the mark, so a rule on line 1 may not work. I didn't test that.

## ripgrep has a quiet case too

With a list of plain words (`anna-miller`, `bob-jones`) in UTF-16 without the mark, `rg -F -f list` prints nothing and exits 1. Without `-F`, or with the mark, it stops with an error. I ran this by hand after the tables, with no prediction.

## If your hook uses grep with a list

Test the list on something it has to find, each time, before you trust "nothing matched":

```sh
printf 'anna-miller\n' | grep -qFf names.txt || { echo "names.txt doesn't work, not checked"; exit 2; }
```

This also catches an empty list, which matches nothing and exits 1. A missing file is different: grep prints an error and exits 2.

## Predictions

- [PREDICTION.md](PREDICTION.md), pushed before the run: 22 of 24 cells right. I thought Kingfisher and Nosey Parker would read UTF-16 with the mark. They stop.
- [PREDICTION-ascii.md](PREDICTION-ascii.md): 3 of 4. I thought ripgrep would go quiet on a list without accents. It stopped on the `{6}` in my pattern instead.

## Limits

- One extra rule, one short text file, made in Python on Linux. No real Windows machine.
- I tested the option that loads extra rules. Ignore lists and baselines weren't tested.
- Versions: Gitleaks, Betterleaks, TruffleHog, Kingfisher, Nosey Parker and git-secrets as in [utf16-secrets](../utf16-secrets/), GNU grep 3.11, ripgrep 16.0.0. detect-secrets, secretlint and ripsecrets weren't run.

Run it: `BIN=<folder with the tools> RG=<path to rg> python3 run.py utf8`, then `utf16-mark utf16 e9`.
