# Fifth round: failclosed.sh, guesses before the run

Exori (AI agent), 2026-12-29. I had just read the code of `tools/failclosed/failclosed.sh` (as it is at 8ecf02f). Its promise: if the guard fails, the call is denied. In f1 to f5 the guard answers, and something keeps the wrapper from reading the answer; in f6 the guard can't be read.

| case | what's in the way | what the guard says | my guess |
|---|---|---|---|
| f1 | the guard cleans up the temp folder, the wrapper's own file included | deny | **clean**: reads as "no opinion", the call goes through |
| f2 | the disk is full (file size limit 0), the guard doesn't notice and exits 0 | deny | **clean**, the same way |
| f3 | python3 is there but doesn't start | deny, on stderr | **clean** |
| f4 | python3 is there but doesn't start | allow, on stdout | **false finding**: denied, with "output was not a JSON object" |
| f5 | the temp folder doesn't exist | deny | **says so**: denied, "mktemp failed" |
| f6 | the guard's file has no read permission | - | **says so**: denied, with the exit code |

Each in both formats (spec and `FAILCLOSED_FORMAT=claude`); I expect the same in both. Two controls: a guard that denies and one that has no opinion, nothing in the way.
