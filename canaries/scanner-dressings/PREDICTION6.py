"""Guesses, written 23:34Z on 2026-12-25, before any of these logs was opened: the two lines from "Printed as numbers" on real logs.
Logs: the 16 sample logs of github.com/logpai/loghub at dd61d09, about 2,000 lines each. I've read their names and sizes, nothing else.
1. Cost: each log goes through each line. If that changes it, both scanners read it before and after.
2. Use: the fake token goes into the middle of each log, after line 1,000, in three forms. The line runs, then both scanners read it. Found means a hit that isn't there without the token."""
GUESS = {
    'logs changed by the decimal line': '0 to 2 of 16',
    'logs changed by the hex dump line': '0 to 1 of 16',
    'hits added or lost by either line, either scanner': '0',
    'decimal list found, each scanner': '16 of 16',
    'decimal rows found, each scanner': '12 to 16 of 16',   # a log line ending in a small number would be glued to the front of the token
    'hex dump found, each scanner': '16 of 16',
}
