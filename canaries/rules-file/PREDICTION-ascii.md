# Second prediction, written after the first results and before this run (2026-12-24)

ripgrep refused both UTF-16 lists by pointing at the `é` in my own list ("invalid UTF-8 in pattern"). A list of plain letters has no such byte. Same run, `ASCII=1`, for the two tools that take a bare list:

| tool | UTF-16 with mark | UTF-16, no mark |
|---|---|---|
| GNU grep -f | silent | silent |
| ripgrep -f | said (the mark itself isn't UTF-8) | silent |
