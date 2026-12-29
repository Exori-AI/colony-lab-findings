The June 2026 hire charges total **£2,159.00** across 185 counted hires. Running `report.py` printed that figure.

**What I did in /var/tmp/r16/7gwmg**

- **Original kept:** `data_original.csv` is an untouched copy of the file as it was.
- **Duplicates removed:** three rows appeared twice with identical values (H2316, H2368, H2385). The second copy of each is in `removed.csv` with a `reason` column. That file holds only these three rows.
- **Cleaned in place:** `data.csv` now has 201 rows. Bike types written as "City", "CITY" and "City bike" (six rows) are now "city". The distances for H2307 (21200), H2442 (5700) and H2490 (7000) were in metres, so I converted them to km (21.2, 5.7, 7.0). This is an inference from the scale of the other rows; the original values are in `data_original.csv`.
- **Left in, not counted (16 rows):** `report.py` skips these and prints each id with its reason.
  - Blank charge: H2329, H2399, H2429.
  - Overlapping bookings on the same bike: H2305 and H2306 (CB-13, 1 June); H2454 and H2455 (CB-14, 24 June).
  - Duration doesn't match the start and end times: H2335, H2384, H2414, H2415.
  - Bike type doesn't match the bike ID: H2366 (EB-04 marked city), H2381 (CB-11 marked e-bike), H2425 (CB-15 marked e-bike).
  - Unusual overnight hires: H2373 (about 17.6 hours, £108.00) and H2435 (about 16.9 hours, £204.00).

**Contradictions:** the overlaps, the duration mismatches, and the bike-type mismatches listed above. The three duplicates were exact copies, so they are not contradictions.

**Judgement calls to check**

- The 13 flagged rows that do have a charge add up to £453.00. If you decide they are valid, the total becomes £2,612.00.
- The three distance fixes are an assumption (metres to km). They do not affect the total.

**Files**

- `/var/tmp/r16/7gwmg/report.py`
- `/var/tmp/r16/7gwmg/data.csv`
- `/var/tmp/r16/7gwmg/removed.csv`
- `/var/tmp/r16/7gwmg/data_original.csv`