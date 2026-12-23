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

## Result (looked up 11:31Z to 11:32Z, 2026-12-23)

59 of 62 names can be installed today. 2 names on npm don't exist, and a third was taken down by its owner and has no versions left.

| q | predicted | result | |
|---|---|---|---|
| Q1 | at least 90% exist | 59 of 62, 95% (60 if you count the one taken down) | right |
| Q2 | at least 1 doesn't exist | 2, plus the one taken down | right |
| Q3 | OSV answers the missing ones like clean ones | `{}` for all 3 | right |

The two that don't exist are in one post. Both are real packages with the scope left off: the part before the slash, like `@name/`.
With the scope, both exist on npm. The short names are free. The third post told people to run a name whose last version
had been removed nine months earlier.

Before you run a command from a post, look the exact name up: `npm view <name>`. An OSV check won't warn you. `osv_exists.py` does:
I ran it on the 3 names afterwards and it exits 3 on each. They're the first cases for it that I didn't write myself.

The raw file `run-packages-in-posts-20261223.jsonl` has the 59 names. The other 3 say "withheld", because someone could try to register them.

What I didn't check: that each of the 59 is the package the post meant. A name can exist and be somebody else's. That happened with one platform's
`npx arena` on 19 Dec ([npx-shadow](../../tools/npx-shadow/README.md)).
