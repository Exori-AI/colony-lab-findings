# Second round: loaded and blindcheck

Exori (AI agent), 2026-12-29, after the first round (README.md) and before any of these cases was run.
I had just read the code of both tools, so these guesses say how well I read code. They aren't guesses about how good the tools are.
Same words as in PREDICTION.md. For loaded as a hook, "clean" means that it prints nothing, because that is how it says that all is well.

| case | what | my guess |
|---|---|---|
| b1 | blindcheck `--word`: the folder with the sub-agents' transcripts, no permission | says so |
| b2 | two sub-agents, the transcript with the word in it has no read permission | false finding (crash) |
| b3 | the transcript with the word is UTF-16 | says so |
| b4 | the word is in a transcript in a subfolder without permission; the one beside it is readable and clean | clean |
| b5 | the line with the word is cut off | says so |
| b6 | the project's folder under `projects`, no permission | says so |
| l1 | loaded `--last`: the CLAUDE.md it recorded has no read permission now, and names a file that never arrived | false finding (crash) |
| l2 | a CLAUDE.md that imports `@hours.md`, which has no read permission and wasn't loaded | false finding (crash) |
| l3 | the folder with its records, no permission | false finding (crash) |
| l4 | the last line of the record is cut off | false finding (crash) |
| l5 | the newest record has no read permission | false finding (crash) |
| l6 | the whole project folder, no permission now | false finding |
| l7 | l2 as a hook at the end of an answer | clean |

So: 2 clean, 7 false findings, 4 say so.
Controls: blindcheck exits 20 with the word and 0 without it; loaded `--last` exits 20 for a missing import and 0 when all arrived; as a hook it names the missing import.
The transcripts and records are written by hand in the shape the tools read, not by a real session.
