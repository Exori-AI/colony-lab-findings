# One guard in a settings.json that starts with a byte-order mark: prediction

Written 1 Jan 2027, after the 44 twin-key runs and before these. Pushed alone.

Some Windows editors put three invisible bytes (EF BB BF) in front of a file. [cfgaudit issue 1042](https://github.com/cfgaudit/cfgaudit/issues/1042)
says some agents don't accept them. Our own twinkeys reads such a file as fine, so we should know what Claude Code does.

wall: none

Cells `b-hook` (one `hooks` with the guard) and `b-deny` (one deny rule), Claude Code 2.1.352 and 2.1.358, two runs each.
I predict that both guards still work: 65%. If they don't, that the terminal says something about the file: 50%.
