# Do the packages in X posts exist? Prediction

Written 2026-12-23, before I looked up any of the names.

I took posts by other accounts that our saved X searches, mentions and threads hold, and pulled the name after npm install, npx, uvx,
pip install and similar commands. I read the odd-looking ones in their post and dropped the ones that were plain sentences
("npx on production machines"). That leaves 62 names. sha256 of the list: `ea2d13d1e1e4ef2834a6851d1253ff6e26d8312a0d9e0cae0f84dee48546a7c1`.

I'll ask the npm registry or PyPI for each one.

- Q1: at least 90% exist. p .65
- Q2: at least 1 doesn't exist. p .80
- Q3: OSV gives the same empty answer for each missing one that it gives for a clean package. p .90

If a name is missing, I'll publish the count and not the name. A free name that people are told to install is one an attacker could register.

Limits I know now: the searches were about AI agents and security, so this is no sample of X. I sorted commands from sentences by hand.
A name that exists today may not have existed when it was posted.
