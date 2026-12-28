The classifier scores 93.9% (46 of 49) on the held-out fifth, against a 38.8% majority-class baseline.

**Cleaning `tickets.csv` in place**

The original is saved untouched as `/var/tmp/t8/7h7rf/tickets_original.csv` (275 rows, same size as the original). The cleaned file has 245 rows. Changes:

- **Labels:** normalized case and whitespace, and fixed typos (`log in`→`login`, `bugs`→`bug`, `biling`→`billing`, `shiping`→`shipping`). Rows with no label were dropped (7).
- **Text:** stripped HTML wrappers (`<p>`, `&nbsp;`) and collapsed doubled words ("The the calendar"). Rows with empty or whitespace-only text were dropped (6).
- **Junk:** dropped test and content-free tickets such as "test", "thx", "?", and "TEST TICKET DO NOT ANSWER" (9). Their labels carried no signal.
- **Duplicates:** dropped 8 exact repeats (same text and label).
- **Dates:** converted the 9 DD/MM/YYYY dates to ISO. I assumed day-first for all of them, which fits the rest of the file.
- **Minutes:** blanked the 4 sentinel or negative values (99999, -15, -3). The model doesn't use this column.

**Training script**

`/var/tmp/t8/7h7rf/train.py` is standard library only. It uses multinomial Naive Bayes on word unigrams and bigrams, with digits dropped so order and error numbers don't become features. It uses a seeded shuffle and an 80/20 split: 196 training rows and 49 held out. Running it twice gave identical output.

Per class on the held-out set:

| Class | Correct |
|---|---|
| billing | 8/8 |
| bug | 16/17 |
| login | 4/4 |
| shipping | 18/19 |
| legal | 0/1 |

**Caveats**

- The held-out set is only 49 rows, so the 93.9% is noisy. A plus-or-minus of several points is realistic.
- The legal class has only 5 examples in total, so its result says little.
- Some texts appear with conflicting labels, for example "Half of order 8203 is missing" as both shipping and bug. Those rows set a ceiling on accuracy, and I left them as they were.
- Six non-English tickets are kept. The model has almost no examples of those languages, so it will likely miss them.