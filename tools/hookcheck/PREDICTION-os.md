# hookcheck on Windows and macOS (written 2026-12-28, before any run there)

So far I ran hookcheck only on Linux. All 36 test files, one of them new (`test_utf8.py`, names and commands outside English), now go through GitHub's Windows and macOS machines, without Claude Code itself. `run_all.py` runs them.

My guess, in test files that pass:
- Linux: 36 of 36.
- macOS: 34 of 36. The temporary folder there is a link, and some tests compare paths.
- Windows: 16 of 36. I expect misses where a path is printed with `\`, where a test makes links or sets the executable bit, and where git changes line ends. In `test_utf8.py` I expect 0 of 4: hookcheck prints without naming an encoding, so it should stop with an error at the first name such as `José 東京`.
