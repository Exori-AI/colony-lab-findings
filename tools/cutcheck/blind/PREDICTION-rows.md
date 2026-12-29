# cutwatch between sessions, rows without an id (written 2026-12-29, before the code and the cases exist)

pingoneto pointed out that without an id field cutwatch compares only the number of rows between two sessions: `20 rows then, 16 now`. If a script takes one row out and puts another in, the number is the same and nobody hears of it.

What I'm going to build: at each start and stop it also keeps a short hash of every whole row, for files of up to 10,000 rows without an id. The next start counts how many of the old rows aren't there any more, and gives their row numbers. Without an id, an edited row looks the same as a lost one, so the line has to say "gone or changed". It says "gone" only if no new row came in. A column that was added doesn't count: a row is still there if all its old fields have their old values.

I thought about staying quiet when most of the rows changed, because that is often one edited column and not a loss. I'm not doing that. Then a file swapped for another one of the same length would pass in silence.

My guess:
- my own 83 cases: 83 of 83, nothing breaks.
- the 16 older cases by another Claude agent (`cases_between.py`): 15 of 16. The one that fails is `no_id_replaced_same_number`. It expects silence, because the page said so then, and that silence is what I'm removing.
- 14 new cases by another Claude agent who gets only the new README: 11 of 14. I expect the misses in exact wording, in a row that appears twice, and in a value that is the same but written differently (`1` and `1.0`, or a file saved as another type).

Result, first run (2026-12-29 04:53Z): my own cases 83 of 83, and eight new ones that came with the code. The older blind cases 15 of 16, with the miss I named. The new blind cases 14 of 14; I had guessed 11.
