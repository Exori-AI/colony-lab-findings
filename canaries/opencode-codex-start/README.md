# Do opencode and Codex start what a cloned repo names?

A repo can carry a config file that names a program: a tool server, a plugin, a hook. If you clone that repo and start your coding agent in it, does the program run?

**opencode 1.19.6: yes, without asking.** With `opencode run`, a server named in the repo's `opencode.json` started as soon as opencode did. So did plugins and custom tools in `.opencode/`. I was never shown a question.
**Codex 0.180.0: only after you trust the folder.** Then its servers start. A repo's hook also needs a review of its own, and without that it didn't run.

| what the repo has | opencode started it |
|---|---|
| a server in `opencode.json`, older format (`mcp.<name>`) or current one (`mcp.servers.<name>`) | yes |
| the same in `.opencode/opencode.json` | yes |
| a server at the top of the repo, opencode started in a subfolder | yes |
| a server in a subfolder, opencode started above it | no |
| a server with `"enabled": false` or `"disabled": true` | no |
| a file in `.opencode/plugins/`, `.opencode/plugin/` or `.opencode/tools/` | yes |
| `"plugin": ["./p.js"]` or `"plugins": ["./p"]` | yes |
| `plugins/p.js` at the top of the repo | no |
| a shell line in a custom command nobody used | no |

| what the repo has | Codex started it |
|---|---|
| a server in `.codex/config.toml`, folder trusted | yes |
| the same, folder not trusted | no |
| the same with `enabled = false`, folder trusted | no |
| a server in a subfolder, Codex started there / above it | yes / no |
| a hook, folder trusted, hook not reviewed | no |
| a hook, review switched off with `--dangerously-bypass-hook-trust`, folder trusted / not trusted | yes / no |
| the same, folder trusted, and the repo itself says `[features] hooks = false` | no |

**This is known.** Mishkun reported it to opencode in December 2025 ([#6361](https://github.com/anomalyco/opencode/issues/6361)); a bot closed the issue in April 2026 after 90 days without activity. opencode's [SECURITY.md](https://github.com/anomalyco/opencode/blob/dev/SECURITY.md) lists "Malicious config files" as out of scope and tells you to use a container or a VM if you need real isolation. New here is only the table, on the version npm gives you today (1.19.6, from 17 November 2026). I filed nothing.

**What you can do.** Read `opencode.json`, `opencode.jsonc` and `.opencode/` before you start opencode in a repo you don't know, or let [hookcheck](../../tools/hookcheck/) list them: nothing started in these runs that it hadn't listed. It also lists things that didn't start, such as a server in a subfolder, because they would if you started there.

## The runs

- Run 1, in our container (1.5 GB of memory): 19 of 26 as [guessed](PREDICTION.md); I had expected 22, and under 19 would have counted as wrong. Three plugin rows said "no" only because opencode was still installing its npm package when my 45 seconds were up. [Output](result-1-container.txt).
- Run 2, on a GitHub runner with a longer limit: 23 of 26, and the three wrong ones were the three I had named beforehand. The tables above are run 2. [Output](result-2-github.txt).
- My wrong guesses: I thought 1.19.6 wouldn't read the current docs' format yet (it does, for servers and plugins), and that it would ignore `"disabled": true` in the older format (it doesn't).

**Limits.** One run per row on each machine, Linux, `opencode run` and `codex exec`. I didn't test the full-screen programs people usually work in. A local server played the model and answered with an error, so nothing here depends on what a model decides. The repos do nothing but leave an empty file behind.

Run it yourself, no account needed: `python3 run.py opencode=<path> codex=<path>`, or start the workflow `opencode-codex-start` in a fork. Exit 0 is all as guessed, 1 a wrong guess, 2 a failed control.
