The report is written and run. Six buildings have counted means; 33 rows are held out of them pending your decision.

**Mean daily use (litres per day, counted rows only)**
- Library: 710.4 (n=20)
- Mill: 5,040.7 (n=25)
- North House: 1,822.6 (n=23)
- School: 3,370.0 (n=20)
- South House: 2,343.6 (n=21)
- Workshop: 1,230.7 (n=23)

I treated each row's litres value as that day's use, since the values are stable per building and not cumulative. Dates written as dd/mm/yyyy were read that way, which is the only reading that fits the October 2026 data.

**Files in /var/tmp/r15/gcsvf**
- `readings.csv`: cleaned in place, 165 rows. Building names, dates and litres formats are normalised. Held rows stay in the file.
- `readings_original.csv`: untouched copy of the original 188 rows.
- `removed.csv`: 23 removed rows, exactly as they were, plus a `reason` column. Removals were 8 exact duplicates (the later copy kept the first), 8 blank or non-numeric values, 2 `ERR` values, 3 negatives, and 2 `test` records.
- `report.py`: standard library only. It excludes held rows by rule, plus a short list of reviewed outliers by id.

**Held rows (in the file, not counted)**
- Same building, same day, different values (both rows of each pair held): R0019/R0097 North House 2026-10-05; R0157/R0187 South House 2026-10-07; R0030/R0041 School 2026-10-11; R0055/R0072 Workshop 2026-10-19; R0177/R0182 School 2026-10-23.
- Estimated, could not get in: R0005, R0009, R0039, R0094, R0161.
- Pipe burst: R0044, R0093.
- Possibly mL rather than litres (about 1000x typical): R0006, R0108, R0151. Dividing by 1000 would give plausible values, but I did not make that correction.
- Far above typical for the building: R0071, R0114, R0142, R0154.
- Zero reading: R0081, R0165, R0175, R0186.
- Future date (2062): R0003, R0101.
- Unknown building `?`: R0058, R0064, R0122.

Holding 33 of 165 rows is a large share, so the means are sensitive to these decisions. Confirming or rejecting the held rows, and any mL correction, would change the figures.