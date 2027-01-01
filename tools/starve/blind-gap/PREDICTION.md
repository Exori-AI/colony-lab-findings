# starve --gap, blind set. Written 2027-01-01T07:50:01Z, before any case was written
starve.py sha256 54ae8985d2c28ab75e5af7b2524beb4e52bb933632c832b82862d4550bd504a4
nonet/sitecustomize.py sha256 e4a39280cc315e0362b16aed579664b4cea9329c1ec97209ac07d8303f9e5361
Earlier work: searched "systematic fault injection fail each HTTP request one at a time" and "service-level fault injection testing inject failure each remote call"; found fail-nth (Linux), Filibuster (2021) and footfault (2026-12-19), all credited in the README.
Ten readers and the key are written by a Sonnet subagent that reads only the README, not the code.
My guess: 7 of 10 match the key (80% range 6 to 9). Misses I expect: two different requests to one address (taken for a retry), threads, a count check that notices the gap but prints it with exit 0.
Score: word for word PASS / FAIL / NO ANSWER against key.json. A key I find wrong by running the case gets said, both numbers printed.
