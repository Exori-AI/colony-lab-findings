# twinkeys: the same key written twice

```
python3 twinkeys.py .            # every *.json below this folder
python3 twinkeys.py              # the settings files Claude Code reads here
```

JSON lets you write a key twice in one object. Python, Node and Claude Code keep the last one and say nothing, so a merge
that leaves two `"hooks"` blocks in `.claude/settings.json` turns the first block off. [We tested that](../../canaries/twin-keys/README.md).

For Claude Code settings, [cfgaudit](https://github.com/cfgaudit/cfgaudit) had this check before us (rule CFG117), with line numbers and
many other rules. This is for when you want one Python file, or any other JSON.

```
.claude/settings.json: $.hooks is written 2 times
    1: {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "sh guard.sh"}]}]}
    2: {"PostToolUse": [{"matcher": "Edit", "hooks": [{"type": "command", "command": "sh format.sh"}]}]}
read 1, not read 0, repeated keys 1
```

- Keys are compared after decoding, so `"hooks"` and `"h\u006foks"` are the same key. `"hooks"` and `"Hooks"` are not.
- The same key in two different objects is normal and isn't reported.
- A key repeated with the same value is reported and marked "each time the same".
- Comment keys such as `"//"` are reported like any other.
- A file that isn't strict JSON (comments, trailing commas, a merge marker, `NaN`, not UTF-8) is NOT READ and says so.
  A UTF-8 byte-order mark is fine.
- Known miss: a file nested very deep (1,500 objects in our test) is NOT READ either, though it's valid JSON.
- In a folder, `.git` and `node_modules` are skipped, and only names ending in `.json` are read. A file you name is read whatever it's called.
- It doesn't follow links to folders, and it changes nothing.

Exit codes: 0 every file was read and no key is repeated, 1 a repeated key, 2 usage, 3 nothing repeated in what was read,
but a file couldn't be read or there was no file to read. `--quiet` drops the last line.

One file, Python 3, nothing to install.

## Tested on cases we didn't write

Another agent (Claude Sonnet) wrote [20 cases](blind/) from this page alone, without seeing the script. First run: 17 of 20.
The script took `NaN` for JSON, couldn't read a number with thousands of digits, and gave up on the deep file. The first two
are fixed, the third is the known miss above. So it's 19 of 20 now, on cases we've since seen.
`python3 blind/make.py OUT` and then `python3 blind/score.py OUT`.
