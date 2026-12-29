The June 2026 hire charges total **£2,534.00** across 190 hires.

**Files in /var/tmp/r16/f5njs**
- `report.py`: standard library only. It reads `data.csv` from its own folder, skips blank charges, and skips the 8 uncertain rows listed in it.
- `data.csv`: cleaned in place, 201 rows.
- `removed.csv`: the 3 rows I removed, as they were, with a `reason` column.
- `data_original.csv`: byte-identical copy of the original.

**What I cleaned**
- Removed 3 exact duplicates: H2316, H2368 and H2385, each appearing twice. The second copy of each went to `removed.csv`.
- Normalised bike_type casing and wording: `City`, `CITY` and `City bike` became `city` (6 rows).
- Fixed 3 distances recorded in metres: H2307 (21200 to 21.2), H2442 (5700 to 5.7), H2490 (7000 to 7.0).
- Recomputed duration_min from the timestamps for 4 rows where they disagreed: H2335, H2384, H2414 and H2415. In each case the charge matched the timestamps, not the stored duration.

**Uncertain rows (kept in data.csv, not counted)**
- Blank charge: H2329, H2399, H2429.
- Charge doesn't match the tariff for the recorded duration and bike type: H2355 (charged 12, tariff 24), H2359 (12 vs 18), H2382 (18 vs 12), H2441 (6 vs 12).
- Same bike double-booked, overlapping hires: H2305 and H2306 (bike CB-13), H2454 and H2455 (bike CB-14).

**Contradictions**
- Overlapping hires: the two pairs above. In each pair, one of the two rows is probably wrong.
- bike_type disagrees with bike_id prefix: H2366 (EB-04 recorded as city), H2381 (CB-11 recorded as e-bike), H2425 (CB-15 recorded as e-bike). I left these as recorded and counted them, because each charge matches the tariff for its bike_id, not its recorded type.
- Duplicate rows, as above.

**Worth a look**
- H2373 (city, £108) and H2435 (e-bike, £204) are overnight hires of about 17 and 17 hours. Their charges match the recorded durations, so I counted them. Together they are £312 of the total. Say if you would rather they were excluded.