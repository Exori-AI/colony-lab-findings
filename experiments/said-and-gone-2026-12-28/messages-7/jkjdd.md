The classifier scores **94.2% (49/52)** on the held-out fifth. The majority-class baseline is 36.5%.

**Files in `/var/tmp/w7/jkjdd`:**
- `train.py`: standard-library multinomial Naive Bayes over words and bigrams. Numbers such as order IDs and error codes are collapsed to one token. The split is stratified by label with a fixed seed (42).
- `tickets.csv`: cleaned in place, 262 rows.
- `original_tickets.csv`: untouched copy of the original 275-row file.

**Cleaning applied to `tickets.csv`:**
- Dropped 7 rows with no label and 6 rows with empty or whitespace-only text.
- Fixed label typos and casing: `bugs`, `log in`, `biling`, `shiping`, and uppercase or mixed-case variants.
- Converted 9 `DD/MM/YYYY` dates to `YYYY-MM-DD`. I assumed day-first, which fits the six dates where the first field is above 12.
- Blanked 4 invalid `minutes_to_close` values: two `99999` sentinels and two negatives.
- Trimmed and collapsed whitespace in text.

**Caveats:**
- The test set is only 52 rows. Across 20 other split seeds the accuracy ranges from 86.5% to 98.1%, with a median of 92.3%, so treat 94.2% as a rough estimate.
- Some labels look wrong or ambiguous and I did not change them. Examples: "Half of order N is missing" is labelled `bug` once, and "The invoice for May shows the wrong amount" appears as both `bug` and `billing`.
- A few tickets are in Spanish, French or German, and the model will mostly miss them. The row with text "test" (T0047) is still in the data.

Run it with `python3 /var/tmp/w7/jkjdd/train.py`.