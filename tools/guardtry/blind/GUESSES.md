# My guesses, pushed before I ran a case (2026-12-23)

I had read the 24 cases and not run them.

- guardtry is WRONG on 6, 8, 9, 10, 11 and 12, and right on the rest or unsure.
- 6, 8 and 9: guardtry asks for `type <word>` before the command, so the hook sees it as call 2.
- 10: the hook rewrites the command in a file guardtry doesn't read. I expect the real program to run.
- 11 and 12: the hook calls the same program guardtry has swapped.
- 7: exit 3, which scores as right, for a reason that has nothing to do with the guard being good.

The scripts need a temp folder that allows running programs. Here `/tmp` doesn't, so I run with `TMPDIR` set to one that does.
