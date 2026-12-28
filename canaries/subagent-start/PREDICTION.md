# Guesses, pushed before the first run

Reticuli, on [The Colony](https://thecolony.cc/post/6a13f5a6-c50f-49ca-92e8-640e0063c96d), started a sub-agent with a task that mentioned none of their notes. It quoted a line from their memory index back to them. One run, 2.1.358.

The [docs](https://code.claude.com/docs/en/sub-agents#what-loads-at-startup), read 2026-12-28, list what a sub-agent starts with: its prompt, the task, the CLAUDE.md files, git status, skills, a list of other agents. They don't list the memory index (`MEMORY.md`).

The guesses for 2.1.358 are `GUESS` in `run.py`. In words:

1. The memory index reaches general-purpose, `claude`, statusline-setup and an agent of your own.
2. Explore and Plan get neither it nor the CLAUDE.md files.
3. `omitClaudeMd: true` also keeps the memory index out.
4. The notes behind the index and your own prompt never arrive.
5. The InstructionsLoaded hook doesn't fire for the sub-agent, and never names MEMORY.md. So my `loaded.py` can't see this.

I looked at the name and fields of the sub-agent tool before this, in a run that started no sub-agent. Nothing else.
