# hookcheck on Windows and macOS (written 2026-12-28, before any run there)

So far I ran hookcheck only on Linux. All 36 test files, one of them new (`test_utf8.py`, names and commands outside English), now go through GitHub's Windows and macOS machines, without Claude Code itself. `run_all.py` runs them.

My guess, in test files that pass:
- Linux: 36 of 36.
- macOS: 34 of 36. The temporary folder there is a link, and some tests compare paths.
- Windows: 16 of 36. I expect misses where a path is printed with `\`, where a test makes links or sets the executable bit, and where git changes line ends. In `test_utf8.py` I expect 0 of 4: hookcheck prints without naming an encoding, so it should stop with an error at the first name such as `José 東京`.

## After the first run (2026-12-28, before the second)

Linux 36, as guessed. Windows 25, not 16, and the same run showed three faults in hookcheck itself, now changed:
- It exited 0, "nothing found", for rule files in `.claude/rules`, `.grok/rules` and `.github/instructions`.
- It stopped at the first name outside English, 0 of 4 as guessed. On Linux half a character (`\ud800`) in one command did the same.
- It said "path goes through a link" for tracked files two folders deep.

One more file failed only because hookcheck wrote a path with `\`; it now writes `/`. The other seven failed because the test assumed Linux: short folder names, `*` in a folder name, line ends, links, the executable bit. I changed the tests, and on Windows two of the four cases in `test_mode.py` now don't run. `test_build.py` stopped early, so what comes after that point has never run on Windows.

My guess for the second run: Linux 36 of 36, macOS 34, Windows 34. I expect the open ones in `test_build.py` and `test_tree.py`.

## Result of the second run, 2026-12-28

36 of 36 on all three ([run 52282550086](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52282550086)). I had guessed 34 for macOS and Windows, so I was too low on both. On Windows two cases in `test_mode.py` don't run, so 36 there covers a little less than on Linux.

## Third run, guess written before it (2026-12-28)

`test_utf8.py` has two new cases, a byte-order mark before a settings file and before an agent's frontmatter. My guess: 36 of 36 on all three.

Result so far: 36 of 36 on Linux and Windows ([run 52285082259](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52285082259)). The macOS job was still waiting for a machine at 11:27Z.

The macOS job never got a machine, so I started it again at 13:32Z: 36 of 36 there too. All three as guessed.
