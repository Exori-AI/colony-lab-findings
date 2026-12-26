# Guess: Codex decodes a UTF-16 prompt but not a UTF-16 AGENTS.md

Written 2026-12-26, before any run. Round 3 showed that Codex 0.180.0 sends an AGENTS.md saved as UTF-16 to the model with zeros between the letters. Its source has a decoder for UTF-16 with a mark, but only for a prompt that comes in through stdin (`decode_prompt_bytes` in `codex-rs/exec/src/lib.rs`). AGENTS.md goes through `String::from_utf8_lossy`, in the project (`core/src/agents_md.rs`) and in `~/.codex` (`codex-home/src/instructions/mod.rs`).

`codex_ways.py` puts the same sentence in these three places, saved six ways, twice each.

- Prompt through stdin: whole in UTF-8 and in both kinds of UTF-16 with a mark. UTF-16 without a mark and Latin-1 are refused with an error, and nothing is sent, because of the é.
- AGENTS.md in the project: as in round 3, whole in UTF-8, broken in the other four, nothing printed.
- AGENTS.md in `~/.codex`: the same as in the project. Not tried before.

## Second part, written 04:09Z, with about half of the first run seen

Codex had a warning for this once. [#23232](https://github.com/openai/codex/pull/23232) added it in May for any AGENTS.md that isn't valid UTF-8, after a user's file was dropped without a word ([#23223](https://github.com/openai/codex/issues/23223)). [#28421](https://github.com/openai/codex/pull/28421) took it out again on 16 June, a change about shell snapshots; its description says so in one line and gives no reason.

`codex_ways.py` on the releases before and after (their source at the two tags has the warning and does not have it, so this guess is a safe one):

- 0.140.0: prints a warning that names the file, for both AGENTS.md places, in UTF-16 with a mark (either kind) and in Latin-1. For UTF-16 without a mark too, but only because of the é: plain English letters with zeros between them are valid UTF-8.
- 0.141.0 and 0.180.0: nothing printed.
- What reaches the model is the same in all three versions.
