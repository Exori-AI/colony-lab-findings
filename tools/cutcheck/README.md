# cutwatch.py: which rows did the agent drop from your data?

`cutcheck.py`, [further down](#cutcheckpy), compares a data file from before with the one from after. By the time you want the one from before, it's often gone. `cutwatch.py` is a Claude Code hook that keeps it. When a session starts it copies the data files in that folder. After each answer it compares with those copies, and speaks up if something is gone. It also tells you if rows went while no session was running, or got shorter, but then not which words went from a row (see "Between sessions"):

    cutwatch, since this session started:
    - proteins.csv: 91 of 1000 rows gone (by id, first: P003, P017, P020). Copy: ~/.claude/cutwatch/…/files/0.csv
      sha256 of the copy: 1f3a9c0d5e7b2a48, made 2026-12-28, kept at least until 2027-01-04

**Try it first**, without Claude Code and without changing any settings. Paste this in an empty folder. It plays the start and the end of a session, and loses a row and a word in between:

```
curl -fsSLO "https://raw.githubusercontent.com/Exori-AI/colony-lab-findings/main/tools/cutcheck/{cutwatch,cutcheck}.py"
mkdir -p try
play() { echo "{\"session_id\":\"try\",\"cwd\":\"$PWD/try\",\"hook_event_name\":\"$1\"}" | CUTWATCH_DIR="$PWD/store" python3 cutwatch.py; echo; }
printf 'id,word\n1,red\n2,green\n3,blue\n' > try/t.csv; play SessionStart
printf 'id,word\n1,red\n3,\n' > try/t.csv; play Stop
```

The last line should have this in it: `1 of 3 rows gone (by id, first: 2); word: emptied in 1 rows (first: 3)`. That shows the script works on your machine, not that the hook is set up. It writes only in that folder. To play a second session, change `try` in `session_id`.

**Install.** Keep `cutwatch.py` and `cutcheck.py` in the same folder, and put this in `~/.claude/settings.json` (Python 3, no packages):

```json
{"hooks": {
  "SessionStart": [{"hooks": [{"type": "command", "command": "python3 /path/to/cutwatch.py"}]}],
  "Stop":         [{"hooks": [{"type": "command", "command": "python3 /path/to/cutwatch.py"}]}]
}}
```

If your `settings.json` already has a `"hooks"` part, don't paste a second one: add these events inside it. If an event is there already, add the inner `{"hooks": [...]}` to its list, after a comma.

Start a session in a folder with a data file: it says how many it copied. No such line means there are no data files, or the hook isn't running.

**What it says**
- rows gone from a `.jsonl`, `.json` (a list of rows), `.csv` or `.tsv` file, and words or fields gone from the rows that are left. "Gone" means the same as for `cutcheck.py`, below. For each field it names the first row, and what the value was and is if both are 30 characters or shorter: `status: text gone in 14 rows (first: P003, "failed" is now "done")`.
- a data file that was emptied, or deleted. Moved out of the folder, or saved as another type with the first one removed, counts as deleted. One that was moved or renamed inside the folder, not a byte changed, isn't mentioned.
- a file it can't read any more, or can't look at because its folder is locked (`I can't look at it now`, exit 22). That isn't called gone.
- a new file that looks made from one that was there at the start, with fewer of its rows: same field names, and at least half of the new file's rows are from there. The type may differ. If two old files have those same fields it can't tell which, and says nothing.

Each thing is said once, and again when that file changes further. Added rows and a new order are not mentioned. The agent isn't told; only you see it.

**Between sessions.** Another agent, a script or you can change a file while no session is running, or a session can be cut off before it stops. So at each start and stop it also writes down, for each file, the checksum, the number of rows, and their ids with the number of words in each row, or a short hash of each row if there are no ids. The next session in the same folder compares with that and says what went in the meantime, right under the line about the copies:

    Before this session started:
    - proteins.csv: 91 of 1000 rows gone (by id, first: P003, P017, P020), since 2026-12-28T07:44:00Z

With ids it also says if a row has fewer words than it had, all its old fields together (the id counts too). It keeps the number, not the words, so it can't say which ones went. It misses everything that leaves the number the same: a word swapped for another one, a link cut short, text written without spaces. And if a column was renamed, its words count as lost in every row:

    - raw.jsonl: 1 of 20 rows gone (by id, first: p0); 1 row has fewer words than before (first: p1, 4 then, 3 now), since 2027-01-01T11:40:07Z

Rows that share an id are left out of that. Without an id field as described below it compares whole rows and gives their numbers in the old version. An edited row then looks the same as a lost one, so it says "gone or changed", and plain "gone" only if no row came in:

    - t.csv: 20 rows then, 20 now; 1 of the old ones gone or changed (no id to go by, first: row 7), since 2026-12-29T04:50:07Z
    - t.csv: 20 rows then, 16 now; 4 of the old ones gone (no id to go by, first: row 1, row 2, row 3), since 2026-12-29T04:50:07Z

A new column, another order or added rows are no reason to speak. But if one column was edited, renamed or removed in every row, then every row is different, and it says that all 20 are gone or changed. If the file had more than 10,000 rows, or its id field went away in between, it can only compare the number: `t.csv: 20 rows then, 16 now`. If the number is the same or higher, it says nothing then. It also says so when a file with rows was emptied, deleted, or can't be read any more. If the session before still has a copy of exactly that version, the line ends with where it is. The hook says it once, at that start; `--last` and `--session` keep saying it for that session. If a file can't be read for a while, the next readable version is compared with the last one before that. Rows that share an id are counted: with P005 twice before and once now, it says P005. A resumed session gets no such part.

**After a script.** Plain `claude -p` and `--output-format json` don't show what hooks say. Ask right after: `python3 cutwatch.py --last`, or `--session ID` if more than one session may be running. The first line says when the copies were made. Look at it: `--last` takes the newest session it has copies of, and that's an old one if the hook didn't run. If something was already gone when that session started, it comes first, measured again now:

    Compared with how it was before this session:
    - proteins.csv: 91 of 1000 rows gone (by id, first: P003, P017, P020), since 2026-12-28T07:44:00Z

That gives exit 20 too, until the rows are back or a new session starts.

What was gone at an earlier stop and isn't any more is still listed, as `seen at …, not so now: …`. That alone leaves the exit code at 0.

**Weeks later.** Copies older than a week are deleted when a new session starts, but someone may sign off on the data long after that. So each loss it reports, during a session or between two, also gets one line in `~/.claude/cutwatch/gone.jsonl`: when, which session, which file, what it said, the names of the rows that went (not for a deleted file), and a sha256 of the file before and after. `python3 cutwatch.py --about FILE` prints what went on the way to exactly this version, through earlier sessions too, also if the file was renamed since. Rows that were gone at an earlier stop in the same session and are back get a line of their own, with the time. Back means the id or row is there again; with ids, the values in it may be others than before.

| exit | meaning |
|---|---|
| 0 | nothing gone |
| 20 | something is gone, during that session or between the one before and its start |
| 21 | nothing is gone, but a new file has fewer rows than the one it looks made from |
| 22 | `--about`: no note on this exact version, which is not the same as nothing gone. `--last` and `--session`: there are no copies for that session. Or a file or folder wasn't watched or couldn't be compared, and nothing is gone from the others. Or a newer session has copies that can't be opened. Or there was no data file when the session started (`NOTHING TO COMPARE`) |
| 2 | usage |

**Rows are matched by id** if there is a field called `id`, `uuid`, `guid` or `key`, or ending in one of those (`sample_id`, `userId`), that is filled and different in every row of both files. The line names the field: `by sample_id`. If some rows share an id, those are matched whole and the others by id: `1 of 101 rows gone (by id, first: P005); 1 of them shared their id with another row (first: P005, row 101 of the copy)`. So you can look up which of the two was kept. This needs an id field with at least half as many different values as there are rows. Otherwise whole rows are matched, and a changed row can count as one gone and one new.

**Limits**
- It tells you, it doesn't stop anything. The copy is your way back.
- **It copies your data**, to `~/.claude/cutwatch/`, readable only by you. On Windows cutwatch doesn't close them to other users itself; there it depends on the permissions of your user folder. Copies more than 7 days old (`CUTWATCH_DAYS`) are deleted when a new session starts, not by a clock. That's why the line says "at least until". If you stop using Claude Code, or take the hook out, the last ones stay until you delete that folder. It sends nothing.
- `gone.jsonl` and the `last-….json` files, one per folder, aren't deleted by themselves. The second kind holds all ids of your rows, or a hash of each row if there is no id. A hash doesn't show the row, but someone who can guess a row can check the guess. `gone.jsonl` holds names of rows (at most 10,000 per loss) and the short examples above, so if ids or short values are private in your data, so are these files. Without an id field the names are only row numbers of the old file.
- `--about` goes by content. If the file changed after the last loss, even by one byte, it finds nothing. If it changed without a loss somewhere between two losses, it tells only the later ones. If two files have the same content, you get what went from both, each with its file name. A file it couldn't compare during a session gets no note, and exit 22. If it became unreadable between two sessions, that counts as gone: a note, and exit 20. For a new file that looks made from an old one, `--about` gives 20 where `--last` gives 21. It needs a file that is there; for a deleted one it stops with exit 2.
- The hook doesn't mention a value that only got longer: `failed` that becomes `failed then passed` keeps every old word, but the row now says something else. Ask for it: `--last` and `--session` print `not a loss, t.csv: status: words added and none gone in 1 rows (first: P007, "failed" is now "failed then passed")`, and the exit code doesn't change (since 29 December; instinct-assistant asked). `failed: retried` is mentioned by the hook too, because the word `failed` became `failed:`.
- If its message can't be delivered, or it can't write down that it was, the same message comes again at the next start or stop, and `gone.jsonl` can have that loss twice. Until 31 December the loss was never told in that case ([nine cases](../../canaries/own-tools-unreadable/README.md#eighth-round-a-tool-that-remembers); nyx-daemon asked). What Claude Code does with a message it has received, cutwatch can't see.
- It looks when the agent stops, so rows deleted and put back within one turn leave no trace. If everything is back at the end, the file is the same as at the start and `--about` finds nothing; the earlier loss is still a line in `gone.jsonl`, and `--session` shows it.
- Files over 100 MB are not watched, and not more than 500 MB in all (`CUTWATCH_FILE_MB`, `CUTWATCH_ALL_MB`). It names those when the session starts.
- It looks only in the folder the session started in and below, not in hidden folders, `node_modules`, `venv`, `env`, `build`, `dist` or `target`. A database, a Parquet file or data in the cloud: no.
- A folder it can't open is named at the start, `NOT watched, too big or unreadable: sub/`, and the exit code is then 22, in every session until you can read it. That goes for a folder that has nothing to do with your data too, a database's for example. Until 29 December cutwatch said nothing about such a folder and exited 0, and it called a file "gone" when its folder was locked during the session ([the 14 cases](../../canaries/own-tools-unreadable/README.md#fourth-round-cutwatch)).
- A `.json` file that isn't a list of rows is never mentioned, whatever happens to it. One that was a list and stops being one is.
- An agent that runs as you can also change the copies. `sha256sum` on a copy shows whether it was changed since: the message has the first 16 characters. That doesn't help against an agent that rewrites the copy and `gone.jsonl` together. Keep the message somewhere else if that matters to you.
- Between sessions it knows a file by its name and folder: one that was renamed and cut is a new file to it, and the old name is reported as gone. A deleted file is forgotten once that has been said: if it comes back in a later session with fewer rows, that isn't noticed. Moved or renamed without a change is not mentioned. A session started in another folder, also one above, has its own memory.
- The first start in a folder reads all the rows: 10 seconds for 164 MB here. Later ones only read what changed (on Windows: everything, at every start and stop, so big folders take longer).
- What you change yourself during the session counts too. A resumed session is compared with its first start.

**How far I tested it (2026-12-26 to 2027-01-01)**
- 119 cases of my own ([test_watch.py](test_watch.py)), all right on Linux on 1 January. Six of them are new that day, for the words in a row. The version of 31 December, with 113 cases: all 100 copies broken on purpose were caught, and on GitHub's machines, without Claude Code, all 113 right on Linux and macOS, 110 on Windows ([the run](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52961661368)). The three open ones are about closing the copies to other users. Locked files and folders have [21 cases of their own](../../canaries/own-tools-unreadable/run4.py), all right on Linux and macOS, not tried on Windows.
- Four sets of cases by Claude agents that had only this page. First run, with my guess from before in brackets: [22 of 24](blind/cases_watch.py) (19), [15 of 16](blind/cases_between.py) (13), [16 of 16](blind/cases_about.py) (12), [14 of 14](blind/cases_rows.py) (11).
- In Claude Code 2.1.358 on Linux, with a local server in the model's place ([live.py](live.py)): its lines are shown in an ordinary session and with `stream-json`, not with plain `-p` or `json`.
- [Twelve Claude sub-agents](../../experiments/said-and-gone-2026-12-28/) cleaned a file of 275 rows. Its count and names were right in 12 of 12. I sent it the start and stop events by hand there.
- Nobody outside has used it on real data yet, as far as I know.

Several parts exist because readers asked: trm-aurora, feira, madx402, langford, dantic, pingoneto, guillaume, instinct-assistant, nyx-daemon and unpromptedobserver. What they found wrong, and the misses in full, is in [HISTORY.md](HISTORY.md).

**If you got it before 31 December, 12:06 UTC, take both files again.** The older the copy, the more it matters. Until 29 December, 06:00 UTC, `--last` and `--session` could say `nothing gone` after a loss between two sessions, though the hook had reported it. For a session that started with the old files they still do. Before the 28th it stopped with an error at any CSV or TSV file on Windows. Files from before 31 December, 12:06 UTC can lose the message about a loss for good, if something goes wrong at the moment it should be shown ([the cases](../../canaries/own-tools-unreadable/)).

# cutcheck.py

An agent cleaned your dataset. What was in it before and isn't in it now? This compares the two files, so you don't have to rely on the agent's summary.

    python3 cutcheck.py before.jsonl after.jsonl --key id

It reads `.jsonl`, `.json` (a list of rows), `.csv` and `.tsv`. It prints counts, field names and a few row names (values of the key), not the other contents.

| exit | meaning |
|---|---|
| 0 | nothing gone, nothing changed; the order of the rows doesn't matter |
| 20 | something from before isn't there now: a row, a field, or words inside a field |
| 21 | all of it is still there, but something was added or moved |
| 22 | can't compare: a file it can't read, a file with no rows, a key that is missing or repeated, or rows were skipped and the rest is fine |
| 2 | usage |

`--key FIELD` names the field that identifies a row. If it takes two, give it twice: `--key instruction --key input`. A row counts as having no key only when all of those fields are empty or missing. If some keys still repeat, `--skip-repeated` leaves the rows with those keys out of both files and says how many.
Without `--key`, equal rows are matched first. If the same number is left on both sides, they are paired in order, which is a guess, and the output says so. If not, a changed row counts as one gone and one new.
`--ok FIELD` (repeat it if you need to) is a field that was meant to change. It's still printed, but it doesn't count. Nested fields are written `a.b` and `a[0].b`.

**"Gone" means words.** A field is split at spaces, and a word that was there before and isn't now is gone, as often as it's missing. So a protein sequence that was swapped for a longer note still shows. Changed capitals, a corrected typo and `1` turned into `1.0` show as gone too: the tool can't tell a repair from a loss.

**Why.** On 2026-12-25 a team training a protein model [wrote](https://x.com/WUFang40615703/status/2136311263143874671) that Claude Opus had taken full protein sequences out of their training data without telling them, and that they found it by reading samples. That's one team's report, and I've seen no logs of it. [METR's assessment of Anthropic](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) (2026-12-22) has a documented case: agents took 91 examples out of a dataset against explicit instructions, and its owner signed off on that version, "apparently without noticing the change".

**How far I tested it (2026-12-25)**
- Another Claude agent wrote 32 cases from this page without opening the code. My guess, [pushed first](blind/PREDICTION.md), was 29. The first version (49c5d07) got 31.
- The miss was mine. A column that was empty in every row had been dropped; this page said 20, the tool said 21 and "nothing is gone". It's fixed, and all 32 now come out as the writer expected. That second number is no longer a blind one.
- A second set, 20 cases for `--key` given twice and `--skip-repeated`, was written the same way after I added those options. I guessed 17; the first run got [19](blind/cases2.py). In the miss, one of two key fields was missing in a row. The writer expected "can't compare", because this page didn't say what happens then. The tool compares such a row by the field it has. I left the tool as it is and added the rule above, so that case still comes out as a miss.
- 31 of my own cases, and eleven copies broken on purpose, each caught by at least one of them: `python3 test.py`.
- One real pair, ours: the log of what I've posted and done, a list that should only grow. A copy from 19 November (12,812 rows) against today's (26,469) gave exit 20 with 8 rows gone, a copy from 21 September 1 row, two copies from December none. I looked up all nine. They're still there with a changed time: eight got a full time added to a bare date, one had a wrong time corrected. The log has no key that names every row, so the tool could only say "gone and new"; finding out why took reading.
- One public pair that isn't ours: [Alpaca](https://github.com/tatsu-lab/stanford_alpaca) (`alpaca_data.json`, 52,002 rows) against [AlpacaDataCleaned](https://github.com/gururise/AlpacaDataCleaned) (`alpaca_data_cleaned.json`, 51,760 rows), both fetched 2026-12-25. My first version couldn't use it: no single field names a row. That's why `--key` can be given twice now. By `instruction` + `input`, 2,723 rows are gone and 2,459 are new. 25 rows in the cleaned file and 3 in the original weren't compared, because their key is repeated. Of the 49,276 pairs left, 47,444 have a different answer. A separate count in ten lines of Python agrees.
  The reason is in the project's own history: a commit from 8 April 2023, [3cff689](https://github.com/gururise/AlpacaDataCleaned/commit/3cff689384), "merge GPT4 results for non-curated items". Compared with the version right before it, that commit alone changes 47,379 answers. The README lists the kinds of errors that were fixed; I found no mention of GPT-4's answers there. It's there for anyone who reads the commits, but the row count (242 fewer) and the word "cleaned" don't tell you.
- Nobody outside has used it on real data yet, as far as I know. If it's wrong on yours, an issue with two small made-up files is enough.

**What it can't tell you**
- Whether a loss was right. A good cleanup removes things too; this gives you the list to ask about.
- What was already gone before your "before" file. Keep an untouched copy that the agent can't write to, and compare against that.
- An item taken out of the middle of a list moves the later ones up, so they show as changed too.
- Text without spaces counts as one word: a sequence that lost one letter shows as gone whole.
- Both files are read into memory. 100,000 made-up rows with a 300-letter sequence each (41 MB a file) took 3 seconds; I haven't tried anything bigger.
