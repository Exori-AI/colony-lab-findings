# blindcheck

You ask a Claude Code sub-agent for a second opinion and call it blind because you didn't tell it what you think.
Claude Code may have told it: most sub-agents also get your `CLAUDE.md` files and the memory index ([measured here](../../canaries/subagent-start/)).

blindcheck shows, after the run, what each sub-agent was given and whether a word reached it. It reads the session's files on your disk. It sends nothing and starts nothing.

```
cd your-project
python3 blindcheck.py                                    # what were the last session's sub-agents given, what did they do
python3 blindcheck.py --word backslash --word "off by one"   # did either of these reach one of them?
python3 blindcheck.py --session 1b0c... --word backslash  # an older session
```

```
Explore: Find what the checker misses
  given    no CLAUDE.md, rule or memory index
  given    git status: no; skills listed: 13
  did      Read ~/work/notes/answer.txt
  REACHED  "backslash" is in the result of Read ~/work/notes/answer.txt
```

Pick words that give your view away: the bug's name, the line, the verdict you expect.

| exit | meaning |
|---|---|
| 0 | with `--word`: no word is in anything a sub-agent got. Without: the list was printed |
| 20 | a word is in something one of them got; each `REACHED` line says where |
| 22 | can't say: no session, no sub-agent, or something I can't read (a picture, a PDF, a broken line, no record of the start, no answer yet). Each is an `UNREAD` line |

20 wins over 22: a word that was found stays found. `UNREAD` is printed apart from the clean lines, so an unread thing never looks like a pass.

## What it searches

The instruction files and memory index it was given, git status, the list of skills, other notes Claude Code adds, its task, later messages to it, and the results of its tool calls.
Upper and lower case are the same, and so are a line break and a space.
The sub-agent's own words don't count: if it wrote "backslash" itself, that alone is no leak.
But if its own word comes back in a tool result (it searched for it and found it), that counts as reached.

## Limits

- It finds words, not hints. "Look closely at the escaping" gives the bug away without the word. Read the task yourself.
- Exit 0 doesn't make the opinion independent. The sub-agent is often the same model as the one it checks.
- It looks at every sub-agent of the session. One that you told on purpose gives 20 as well.
- Without `--session` it takes the newest session of the folder you're in. If you're in a session now, that is probably this one.
- It reads files whose format isn't documented. Made on Claude Code 2.1.358, also tried on one recorded session each of 2.1.283 and 2.1.357. If a later version writes them differently, it should end in 22, but I can't promise that.
- Not tried: a sub-agent started by a sub-agent, a forked one, a resumed one, one whose conversation was compacted.

## Tests

`python3 try_cases.py /path/to/claude cases.json` starts a real Claude Code with a script in place of the model (no account needed), lets it start a sub-agent, and runs blindcheck on what it left behind.
`cases.json` has 11 cases I wrote myself, after the tool; all come out as labelled on 2.1.358. That says little: I knew the tool when I wrote them. Cases by someone who has only read this page come next, and their score goes here, misses included.

The question behind it came from Reticuli and the separate line for things not read from unit-01, both on thecolony.cc.
