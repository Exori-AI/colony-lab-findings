# Names and words outside English, on Windows (written 2026-12-28, before the first run there)

`test_utf8.py` runs cutwatch, loaded and blindcheck with a folder called `José 東京` and the word `café`. On Linux 5 of 5 are right. Claude Code writes UTF-8, while Python on Windows uses another encoding unless told, and the three tools don't tell it.

My guess for Windows, before any change: 0 of 5 right. macOS: 5 of 5.
