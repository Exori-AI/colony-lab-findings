# starve, blind set 1. Written 2027-01-01T03:01:15Z, before any case was opened or run
starve.py sha256 e7ba86c3c8f241a8e75c36faa6bfabe8d99ccfbf15840aa48e8a7e7ecbad8481 (commit e1b45c0).
Ten readers and the key are written by a Sonnet subagent that reads only the README, not the code.
My guess: 7 of 10 match the key (80% range 5 to 9). Misses I expect: retries that succeed on a second server, threads (order of requests), a subprocess.
Score: word for word PASS / FAIL / NO ANSWER against key.json. A key I find wrong by running the case gets said, both numbers printed.
