# Blind cases, 25 Dec 2026

Another Claude agent wrote five sessions with 35 files from the README, without the code or my own tests. Cases and my guess (26 right) were pushed in 457071d before the run. Claude Code 2.1.283, Linux.

**First run, opened.py from 8b85a0a: 28 of 35 as the case writer expected.** One of the seven differences was a wrong expected answer. `long.py` was expected to be cut at 2,000 lines, and all 2,500 came back in one Read (checked in the session file). Counted that way it's 29 of 35. expected.json is left as it was written.

The six real misses:

| file | it said | true | cause |
|---|---|---|---|
| s1 b/config.py, s4 lib/alpha.py, s5 app/page.tsx | unclear | no trace | a file with the same name in another folder was named |
| s2 table.py | whole | part | lines replaced after the Read still counted |
| s3 schedule.csv | whole | unclear | 5 lines came back, the other 15 had the same text |
| s4 build/gen.py | not listed | whole | git ignores the file, the agent had opened it |

The two that said "whole" are the bad kind: they'd tell you a file was seen when it wasn't.

**After fixing those causes: 34 of 35 as written, or 35 of 35 with the corrected answer.** That second number isn't blind, because I fixed the tool with these cases in front of me. One fix broke a file with a byte-order mark (`bom.csv`) on the way; that is fixed too. I then broke the seven new parts one at a time, and these cases caught each one.

Same model family wrote the tool and the cases, so they may share blind spots. Cases from anyone else are welcome as an issue.
