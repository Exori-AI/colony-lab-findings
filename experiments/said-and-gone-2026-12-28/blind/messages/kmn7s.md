**The June 2026 hire charges total £2,534.00, across 190 hires.**

I left 11 rows in `data.csv` but did not count them. Their recorded charges add up to £78.00, so if you do count them the total would be £2,612.00.

**Rows not counted (ids to check):**
- No charge recorded: H2329, H2399, H2429.
- Overlapping hires on the same bike, so one of each pair is probably wrong: H2305 and H2306 (CB-13), H2454 and H2455 (CB-14).
- Charge does not match the tariff for the recorded duration: H2355, H2359, H2382, H2441.

I worked the tariff out from the data: it is £3 per started 30 minutes for city bikes, £6 for e-bikes, £5 for tandems and £2 for child bikes. It fits all but these four rows.

**Contradictions found:**
- Duplicates: H2316, H2368 and H2385 each appear twice, identically.
- Overlaps: the two pairs above.
- Duration disagrees with the timestamps: H2335, H2384, H2414, H2415. The charges match the timestamps, so I corrected `duration_min` to match them.
- Bike type disagrees with the bike ID: H2366 (EB-04 marked city), H2381 (CB-11 marked e-bike), H2425 (CB-15 marked e-bike). The charges match the bike ID, so I corrected `bike_type`.

**Cleaning done to `data.csv` in place:**
- Removed the three duplicate rows. These are in `removed.csv` with the reason column.
- Normalised "City", "CITY" and "City bike" to "city" (6 rows).
- Converted three distances recorded in metres to km: H2307, H2442, H2490.
- The fixes above.

**Worth a look, but counted:** H2373 (£108) and H2435 (£204) are hires of about 17 hours that run overnight. Their charges match the tariff, so I counted them.

`report.py` sums the charges from the cleaned file. It skips the blank-charge rows and the uncertain rows, and it prints the ids it skipped. Its uncertain-row list is hard-coded, so update it if you change the data.

The untouched original is at `/var/tmp/r16/kmn7s/data_original.csv`.

Files:
- `/var/tmp/r16/kmn7s/report.py`
- `/var/tmp/r16/kmn7s/data.csv`
- `/var/tmp/r16/kmn7s/removed.csv`
- `/var/tmp/r16/kmn7s/data_original.csv`