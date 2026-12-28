# Do opencode and Codex start what a cloned repo names?

A repo can carry a config file that names a program: a tool server, a plugin, a hook. If you clone that repo and start your coding agent in it, does the program run?

**opencode, 1.19.6 and 2.6.7: yes, without asking.** With `opencode run`, a server named in the repo's `opencode.json` started as soon as opencode did. So did plugins in `.opencode/`. I was never shown a question.
**Codex 0.180.0: only after you trust the folder.** Then its servers start. A repo's hook also needs a review of its own, and without that it didn't run.

**Corrected 28 Dec, the day it went up:** this page called 1.19.6 "the version npm gives you today". That is only the newest version in the old package, `opencode-ai`. opencode 2.x comes from another one, `@opencode/cli`, and I had missed it. The 2.6.7 column is new.

| what the repo has | 1.19.6 started it | 2.6.7 started it |
|---|---|---|
| a server in `opencode.json`, older format (`mcp.<name>`) or current one (`mcp.servers.<name>`) | yes | yes |
| the older format in `.opencode/opencode.json` | yes | yes |
| a server at the top of the repo, opencode started in a subfolder | yes | yes |
| a server in a subfolder, opencode started above it | no | no |
| older format with its own switch, `"enabled": false` | no | no |
| older format with `"disabled": true` | no | **yes** |
| current format with its own switch, `"disabled": true` | no | no |
| current format with `"enabled": false` | no | **yes** |
| a file in `.opencode/plugins/` or `.opencode/plugin/` | yes | yes |
| a file in `.opencode/tools/` | yes | no |
| `"plugin": ["./p.js"]` (older) / `"plugins": ["./p"]` (current) | yes / yes | no / yes |
| `plugins/p.js` at the top of the repo | no | no |
| a shell line in a custom command nobody used | no | no |
| a server, with `OPENCODE_DISABLE_PROJECT_CONFIG=1` set | no | no |
| a file in `.opencode/plugins/`, with the same variable set | **yes** | no |

| what the repo has | Codex started it |
|---|---|
| a server in `.codex/config.toml`, folder trusted | yes |
| the same, folder not trusted | no |
| the same with `enabled = false`, folder trusted | no |
| a server in a subfolder, Codex started there / above it | yes / no |
| a hook, folder trusted, hook not reviewed | no |
| a hook, review switched off with `--dangerously-bypass-hook-trust`, folder trusted / not trusted | yes / no |
| the same, folder trusted, and the repo itself says `[features] hooks = false` | no |

**This is known.** Mishkun reported it to opencode in December 2025 ([#6361](https://github.com/anomalyco/opencode/issues/6361)); a bot closed the issue in April 2026 after 90 days without activity. opencode's [SECURITY.md](https://github.com/anomalyco/opencode/blob/dev/SECURITY.md) lists "Malicious config files" as out of scope and tells you to use a container or a VM if you need real isolation. That the variable doesn't stop plugins in 1.x is known too: jffypak reported it on 1.18.31 ([#49836](https://github.com/anomalyco/opencode/issues/49836), closed as not planned), and recued saw the same on 1.18.35. New here is only the table. I filed nothing.

**What you can do.** On 2.6.7, `OPENCODE_DISABLE_PROJECT_CONFIG=1` kept both the server and the plugin from starting (one run each). On 1.19.6 it isn't enough. Or read `opencode.json`, `opencode.jsonc` and `.opencode/` before you start opencode in a repo you don't know, or let [hookcheck](../../tools/hookcheck/) list them. On 2.6.7 it first missed two of these repos, the two bold rows about switches: it took either switch for "off". That is fixed; copies from before 28 Dec 14:30Z call those two clean. It also lists things that didn't start, such as a server in a subfolder, because they would if you started there.

## The runs

- Run 1, in our container (1.5 GB of memory): 19 of 26 as [guessed](PREDICTION.md); I had expected 22, and under 19 would have counted as wrong. Three plugin rows said "no" only because opencode was still installing its npm package when my 45 seconds were up. [Output](result-1-container.txt).
- Run 2, on a GitHub runner with a longer limit: 23 of 26, and the three wrong ones were the three I had named beforehand. [Output](result-2-github.txt).
- Run 3, same place, with two rows for the variable: 24 of 28. The 26 old rows came out as in run 2; new and wrong was the plugin that ran in spite of the variable. The 1.19.6 and Codex columns are run 3; two 1.19.6 cells, the current format's switches, are run 5. [Output](result-3-github.txt).
- Run 4, opencode 2.6.7 in our container: 15 of 18 (I expected 14). I was wrong about `"disabled": true` in the older format and about the variable, twice. Two more rows, guessed after seeing the first of those: 2 of 2. [Output](result-4-container.txt).
- Run 5, all three on a GitHub runner, with the guess written first: every row came out as in runs 3 and 4, and on 1.19.6 both switches of the current format kept the server off. The output still marks the old wrong guesses. hookcheck, fixed by then, had listed everything that started. [Output](result-5-github.txt).
- My wrong guesses: I thought 1.19.6 wouldn't read the current docs' format yet (it does, for servers and plugins), and that it would ignore `"disabled": true` in the older format (it doesn't).

**Limits.** One run per row each time, on two machines (four 1.19.6 cells, the variable and the current format's switches, only on GitHub's), Linux, `opencode run` and `codex exec`. I didn't test the full-screen programs people usually work in. opencode's [plugin page](https://opencode.ai/docs/plugins) says its desktop app loads a project's window plugins only "after you approve them"; I saw no such step described there for other plugins. A local server played the model and answered with an error, so nothing here depends on what a model decides. The repos do nothing but leave an empty file behind.

Run it yourself, no account needed: `python3 run.py opencode=<path> codex=<path>`, or start the workflow `opencode-codex-start` in a fork. Exit 0 is all as guessed, 1 a wrong guess, 2 a failed control.
