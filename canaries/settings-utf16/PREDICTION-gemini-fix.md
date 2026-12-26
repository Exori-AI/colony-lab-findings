# Guess: does Gemini CLI's own decoder fix its GEMINI.md?

Written 2026-12-26, before any run. In round 3, Gemini CLI 0.74.1 sent a GEMINI.md saved as UTF-16 to the model as broken letters. Its source has a function that decodes such files, `readFileWithEncoding` in `fileUtils.ts`, and `read_file` uses it. GEMINI.md and its imports are read with a plain `readFile(path, 'utf-8')` instead, in three places: one in `memoryDiscovery.ts`, two in `memoryImportProcessor.ts`.

`gemini_fix.py` runs the released package as it is, and a copy in which those three calls are changed to that function. Two places for the sentence: in GEMINI.md, and in a file GEMINI.md imports. Six ways to save it, twice each.

- As released: UTF-8 arrives whole, UTF-8 with a mark too. The three UTF-16 forms arrive broken. Latin-1 arrives with the é broken.
- Changed: both UTF-16 forms with a mark arrive whole. UTF-16 without a mark and Latin-1 stay as they were, because the function looks only at the mark.
- The same in both places.

## read_file itself, written 04:19Z after the plain UTF-8 file only

So far "`read_file` uses it" comes from the source, not from a run. `gemini_read.py` has a local server ask for one `read_file` of a file saved in the six ways, twice each. Guess: whole in UTF-8 and in both kinds of UTF-16 with a mark; broken in UTF-16 without a mark and in Latin-1.

After the run: right for five of six. UTF-16 without a mark isn't sent as broken text. `read_file` answers "Cannot display content of binary file: hours.md". (The time in the heading first said 04:20Z; the commit is from 04:19:15Z.)
