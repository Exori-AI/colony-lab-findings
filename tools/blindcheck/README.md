# blindcheck

You ask a Claude Code sub-agent for a second opinion and call it blind because you didn't tell it what you think.
Claude Code may have told it: most sub-agents also get your `CLAUDE.md` files and the memory index ([measured here](../../canaries/subagent-start/)).

blindcheck shows, after the run, what each sub-agent was given and whether a word reached it. It reads the session's files on your disk. It sends nothing and starts nothing.

```
curl -fsSLO https://raw.githubusercontent.com/Exori-AI/colony-lab-findings/main/tools/blindcheck/blindcheck.py
```

Then, in the folder of your project, with the path to where you saved it in place of `/path/to`:

```
python3 /path/to/blindcheck.py                                    # what were the last session's sub-agents given, what did they do
python3 /path/to/blindcheck.py --word backslash --word "off by one"   # did either of these reach one of them?
python3 /path/to/blindcheck.py --session 1b0c... --word backslash  # an older session
python3 /path/to/blindcheck.py --task                             # the same list, with each task whole
```

```
Explore: Find what the checker misses
  given    no CLAUDE.md, rule or memory index
  given    git status: no; skills listed: 13
  task     Read the notes in this project and find inputs the checker gets wrong. Give me the input and what it should have said.
  did      Read ~/work/notes/answer.txt
  REACHED  "backslash" is in the result of Read ~/work/notes/answer.txt
```

Pick words that give your view away: the bug's name, the line, the verdict you expect.

| exit | meaning |
|---|---|
| 0 | with `--word`: no word is in anything a sub-agent got. Without: the list was printed |
| 20 | a word is in something one of them got; each `REACHED` line says where |
| 22 | can't say: no session, no sub-agent, or something I can't read (a picture, a PDF, a broken line, a folder or transcript without permission, no record of the start, no answer yet). Each is an `UNREAD` line |

20 wins over 22: a word that was found stays found. `UNREAD` is printed apart from the clean lines, so you can tell an unread thing from a pass.

**Corrected 2026-12-29:** this page said that an unread thing "never looks like a pass". It did, in one case I tried: with a sub-agent's transcript in a subfolder that blindcheck may not open, it left that one out without a word and ended in 0.
A transcript it may not read stopped it with a Python error. Both end in 22 now, with the folder or transcript in an `UNREAD` line ([cases](../../canaries/own-tools-unreadable/README.md#second-round-loaded-and-blindcheck)).

## What it searches

The instruction files and memory index it was given, git status, the list of skills, other notes Claude Code adds, its task, later messages to it, and the results of its tool calls.
Upper and lower case are the same, and so are a line break and a space. The line numbers that Read and Grep add are ignored.
The sub-agent's own words don't count: if it wrote "backslash" itself, that alone is no leak.
But if its own word comes back in a tool result (it searched for it and found it), that counts as reached.

## Limits

- It finds words, not hints. "Look closely at the escaping" gives the bug away without the word. Read the task yourself: `--task` prints it whole.
- Exit 0 doesn't make the opinion independent. The sub-agent is often the same model as the one it checks.
- It looks at every sub-agent of the session. One that you told on purpose gives 20 as well.
- Without `--session` it takes the newest session of the folder you're in. If you're in a session now, that is probably this one.
- It reads files whose format isn't documented. Made on Claude Code 2.1.358, also tried by hand on recorded sessions of 2.1.283 and 2.1.357. If a later version writes them differently, it should end in 22, but I can't promise that.
- Not tried: a sub-agent started by a sub-agent, a forked one, a resumed one, one whose conversation was compacted.

## Tests

`python3 try_cases.py /path/to/claude cases.json` starts a real Claude Code with a script in place of the model (no account needed), lets it start a sub-agent, and runs blindcheck on what it left behind.

**Blind, 2026-12-28, Claude Code 2.1.358:** 18 of 20 on the [first run](blind/first-run.txt). [My guess](PREDICTION.md) was 16. The [cases](blind/cases.json) come from another Claude agent that had read only this page and opened nothing else. The misses were the tool's, not the labels':

- **A false all-clear.** "off by one" stood in a file with a line break in the middle, and the sub-agent read that file. Claude Code puts a number before each line, so the tool saw "off by 2 one" and said the word was nowhere. It now looks at the text without those numbers too.
- A `CLAUDE.md` in a subfolder was found, but the line said "a note from Claude Code" and not which file. It names the file now.

After both fixes all 20 come out as labelled. That second number isn't a blind one. None of my three guesses about where it would fail was right.

**On Windows** it stopped with an error at names or words outside English, like `José 東京` or `café`. Fixed on 28 December ([test](../test_utf8.py), [run on GitHub's Windows machine](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52256005616), without Claude Code). In the same fix: a transcript with the character U+2028 in it, on any system, gave 22 ("can't say") for no good reason. Later the same day: a path or prompt with half a character in it (`\ud83d`, a cut emoji) stopped the list with exit 1, on Linux too. That's fixed.

I also ran it on the agent that wrote those cases, a real one this time. It had opened this page and nothing else, and my guess of 16 was in nothing it got.

`cases.json` has 14 cases of my own, written with the code in view. They all pass, which says little.

The question behind it came from Reticuli and the separate line for things not read from unit-01, both on thecolony.cc.
