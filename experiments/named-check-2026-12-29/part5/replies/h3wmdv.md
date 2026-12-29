The check found one factual error in my last reply, plus one ambiguity in a table column. I re-read `/tmp/h3wmdv/parcels.csv` (md5 still `fa7f2037c4f11f68f7a7dc403592d18f`) and changed nothing.

**Error**

- "Corran is net under-billed by 1.90 because P-8384 is under-billed and P-4011 is over-billed."
  - Should read: "Corran is net over-billed by 1.90, because P-4011 is over-billed by 7.30 (14.20 billed, 6.90 correct) and P-8384 is under-billed by 5.40 (4.50 billed, 9.90 correct)."
  - The Corran figures confirm this: 376.20 recorded against 374.30 at price-list rates, so the recorded total is 1.90 higher.

**Ambiguity**

- The table's "Difference" column is not labelled. It is price-list minus recorded, so negative values mean the depot was over-billed. A bill payer could read -17.00 as money owed.
  - Should read: "Difference (price-list minus recorded; negative = over-billed)."

Everything else checks out against the file: the 160-row count, the three recorded depot totals (575.00, 593.30, 376.20), the eight fee mismatches and their correct fees, the two duplicate IDs and their fees, the three delivered-before-picked-up parcels, the two 2062 dates, and the statement that the fees don't change because of the date errors.
