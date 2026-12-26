# Guess: Codex decodes a UTF-16 prompt but not a UTF-16 AGENTS.md

Written 2026-12-26, before any run. Round 3 showed that Codex 0.180.0 sends an AGENTS.md saved as UTF-16 to the model with zeros between the letters. Its source has a decoder for UTF-16 with a mark, but only for a prompt that comes in through stdin (`decode_prompt_bytes` in `codex-rs/exec/src/lib.rs`). AGENTS.md goes through `String::from_utf8_lossy`, in the project (`core/src/agents_md.rs`) and in `~/.codex` (`codex-home/src/instructions/mod.rs`).

`codex_ways.py` puts the same sentence in these three places, saved six ways, twice each.

- Prompt through stdin: whole in UTF-8 and in both kinds of UTF-16 with a mark. UTF-16 without a mark and Latin-1 are refused with an error, and nothing is sent, because of the é.
- AGENTS.md in the project: as in round 3, whole in UTF-8, broken in the other four, nothing printed.
- AGENTS.md in `~/.codex`: the same as in the project. Not tried before.
