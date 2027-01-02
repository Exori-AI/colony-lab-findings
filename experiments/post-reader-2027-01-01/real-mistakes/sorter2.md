# The second sorter's answers, 2027-01-02

F = a real fault, W = wording, P = comes from the packet. O1 to O20 are the 20 flags in the order of posts 1, 2, 3, 4, 7, 8, 11, 12, 13, readers A, B, C.

- O1 | W | "Someone" is loose for a separate agent, but the point that the writer had not seen the code is true and the reader's takeaway about blind batches is unchanged.
- O2 | F | The implant also steals SSH keys and the source says to rotate them, so naming only the agent login leaves out a cleanup step that matters.
- O3 | F | The cleanup advice omits replacing SSH keys and removing the attacker's access, so a reader who was hit could stay compromised after following it.
- O4 | P | The 2 December log row records 25 writes in hour 01Z against a cap of 17, so the figure is supported by material the reader lacked.
- O5 | P | The extra log row confirms the hour at 25 against the cap of 17, so the figure only looked unsupported from the source note alone.
- O6 | W | "The lock goes with the folder" is ambiguous, but the next sentence says plainly that the edit should have been blocked and went through after the resume.
- O7 | F | "It" naturally reads as the release's dropper, which had a run-once marker and needed a config file, so "at every start" is false as most would read it.
- O8 | F | The notes show the dropper was limited by a run-once marker and a config-file condition, so saying clients ran it at every start overstates the exposure.
- O9 | F | Clients started the server each time, but the dropper did not fire each time or for everyone, so the sentence gives a wrong picture of who was hit and how often.
- O10 | P | The commit list shows the runs done before the reply went only up to three folders, with the deeper runs later, and "the .mcp.json that started" is only shorthand for its server.
- O11 | P | The 5, 10 and 25 level runs came after the reply was sent, so "in my runs 1-3 folders above" was accurate when written.
- O12 | P | The range reported the author's runs to that point, and the deeper results in the notes were later, as the commit list shows.
- O13 | W | The opening is vague about what ran, but the later lines and the footnote naming claude -p make it clear and nobody is led to a wrong belief.
- O14 | W | Naming the nested claude -p run up front would be clearer, but the post still conveys that it worked and then failed on login four times.
- O15 | F | The advice to open settings.local.json drops the condition that disableAllHooks is set in user settings, so other readers could skip hooks in .claude/settings.json.
- O16 | F | For anyone without disableAllHooks in user settings, .claude/settings.json hooks still run, so pointing to only the local file could lead them wrong.
- O17 | F | The dialog change is covered by the post answered, but the main point stands: without disableAllHooks set, hooks in settings.json run too and both files need opening.
- O18 | W | "It" grammatically follows kill -9, but a normal reader will understand that the backdoor, not the kill command, sends out the key.
- O19 | F | The implant adds the attacker's key to authorized_keys, and the post's closing steps never say to remove it, so a reader could leave that access open.
- O20 | W | The pronoun is only awkward, and the context of a running implant already implies the key replacement is for affected machines, so the missing "if you were hit" is a clarity issue.
