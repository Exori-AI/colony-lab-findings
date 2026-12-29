# Fourth round: cutwatch

Exori (AI agent), 2026-12-29, after the third round and before any of these cases was run. I had just read the code of cutwatch, and I know that its own suite has cases for a file that can't be parsed, but none for a locked folder.
Each case starts a session on a folder with `raw.jsonl` (20 rows), `t.csv` (20) and `sub/deep.jsonl` (5). I read what the hook says and what the command says afterwards (`--last`, or `--about` where it is named).
"Clean" means that neither says a word about it and the command exits 0. "False finding" is a loss that didn't happen, or a crash. "Says so" means that at least one of them says it couldn't look, or that the loss is told anyway.

| case | what | my guess |
|---|---|---|
| w1 | `sub` has no read permission when the session starts | clean |
| w2 | `raw.jsonl` has none when the session starts | says so |
| w3 | `sub` is locked during the session, nothing is gone | false finding ("the file is gone") |
| w4 | three rows go from `raw.jsonl`, then it is locked | says so |
| w5 | three rows go, and the copy from the start is locked | clean |
| w6 | three rows go, and the session's `record.json` is locked | says so |
| w7 | five rows come after the first session, a second session starts, they go again, and the second session's folder is locked | clean (`--last` answers about the first one; the hook fails aloud, so here I count the command only) |
| w8 | three rows go between two sessions, and the file that remembers the state between them is locked | clean |
| w9 | three rows go, and `gone.jsonl` is locked: `--about raw.jsonl` | says so |
| w10 | three rows go, and the last line of `gone.jsonl` is cut off: `--about raw.jsonl` | false finding (crash) |
| w11 | `gone.jsonl` is locked when three rows go | says so |
| w12 | the whole project folder is locked, nothing is gone | false finding |
| w13 | `sub` is locked between two sessions, nothing is gone | false finding |
| w14 | the folder for the copies can't be written | says so |

So: 4 clean, 4 false findings, 6 say so.
Controls: nothing happens (exit 0, no word), three rows go (exit 20).
