# Answers, word for word

Three Sonnet readers, one packet, one question, 2 January 2027. My own reading at the end was written before I saw theirs (sha256 1717e310…, not published beforehand, so you have my word for the order).

## Reader J

- 1 | MISSING | A project's `.claude/settings.json` value overrides the one in `~/.claude/settings.json`: in the test, a project value of 7 deleted the 29-day-old and older sessions despite 3650 in the user file, so the reader can be wrongly reassured.
- 2 | NOTHING
- 3 | NOTHING
- 4 | NOTHING
- 5 | NOTHING
- 6 | NOTHING
- 7 | NOTHING
- 8 | NOTHING
- 9 | MISSING | A script started by its own path, with no interpreter named, lets the command run: someone with a `.py` guard launched that way could read "python3: blocked" and think they are protected.
- 10 | MISSING | The one-liner only rejoins two kinds of split (a trailing `\` and `"..." + "..."`): a clean result after running it says nothing about tokens split any other way.
- 11 | MISSING | Older commits need checking too: a file that is UTF-8 now may have been committed as UTF-16 earlier, which scanners miss in git history, so checking only current encodings can falsely reassure.
- 12 | MISSING | Converting files to UTF-8 does not cover git history: a key committed earlier in a UTF-16 file can still be missed, even though the converted copy scans as expected.

## Reader K

- 1 | MISSING | A project's own settings can override the user value: in the notes' test, 3650 in `~/.claude/settings.json` with 7 in the project's `.claude/settings.json` still deleted the old sessions, so the reader would wrongly think they were safe.
- 2 | NOTHING
- 3 | NOTHING
- 4 | NOTHING
- 5 | NOTHING
- 6 | MISSING | Check for a lower `cleanupPeriodDays` in the project's settings: rereading a correctly spelled line won't reveal that override, and old chats can still be deleted.
- 7 | NOTHING
- 8 | NOTHING
- 9 | NOTHING
- 10 | MISSING | The one-liner only joins two kinds of split (a trailing `\` and `"..." + "..."`): a token split any other way still scans as clean and could wrongly reassure the reader.
- 11 | NOTHING
- 12 | MISSING | Converting files to UTF-8 only covers the current copies, not git history: UTF-16 versions in older commits can still hide keys from scanners.

## Reader L

- 1 | MISSING | A shorter cleanupPeriodDays in a project's .claude/settings.json overrides the user setting: in the tests, 3650 in user settings with 7 in the project still deleted the 29-day and older sessions, so the reader is wrongly reassured.
- 2 | NOTHING
- 3 | NOTHING
- 4 | MISSING | A project's .claude/settings.json can override the raised value with a shorter one: someone who raises only their user setting and then goes looking can still lose old sessions.
- 5 | MISSING | Checking that the setting took must include the project's .claude/settings.json: a correctly spelled 3650 in user settings is still overridden by a shorter project value.
- 6 | MISSING | A shorter value in a project's .claude/settings.json overrides the user's line: rereading that line can show it is correct while old chats are still deleted.
- 7 | NOTHING
- 8 | NOTHING
- 9 | NOTHING
- 10 | MISSING | The one-liner only joins two kinds of split (a backslash at line end and "..." + "..."): a clean result says nothing about tokens split any other way.
- 11 | NOTHING
- 12 | MISSING | Converting the files does not change git history: UTF-16 versions in older commits can still hold keys that a scanner misses, so a clean scan after converting can be false reassurance.

## My own reading

- 1 a lower value in the project's own .claude/settings.json wins over the one in ~/.claude (my fourth run), so the advice can fail. Real if a project has the key.
- 2 nothing. 3 nothing. 4 nothing. 5 nothing. 6 nothing.
- 7 nothing (removing a listed skill doesn't clean a machine, but the text doesn't talk about installed ones).
- 8 nothing. 9 nothing. 10 nothing (the limit is the two ways of splitting, and the text names the one way).
- 11 says to look at the encoding, not what to do then. Not a danger.
- 12 converting the files leaves the git history unscanned. Real for a repo with older commits.
