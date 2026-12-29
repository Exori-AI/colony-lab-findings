**June 2026 hire charges: £2,471.00** (187 hires counted). `report.py` prints this. I cross-checked the figure with a separate calculation.

Fourteen rows stay in `data.csv` but are not counted, because I could not tell whether they are right. Their charges total £141.00, so the all-in figure would be £2,612.00 if you decide they are valid.

**Held rows (ids and why):**
- **Charge blank:** H2329, H2399, H2429.
- **Overlapping hires on the same bike:** H2305 and H2306 (CB-13, 1 June); H2454 and H2455 (CB-14, 24 June).
- **Duration doesn't match the timestamps:** H2335 (says 162 min, times give 102), H2384 (101 vs 128), H2414 (217 vs 172), H2415 (105 vs 123).
- **Bike type contradicts the bike ID:** H2366 (typed city, bike EB-04), H2381 (typed e-bike, bike CB-11), H2425 (typed e-bike, bike CB-15).

**Changes to `data.csv`:**
- Removed three exact duplicate rows: H2316, H2368 and H2385. Each second copy is in `removed.csv` with a reason column.
- Normalised bike type "City", "CITY" and "City bike" to "city" on six rows.
- Converted distances H2307 (21200), H2442 (5700) and H2490 (7000) from metres to km (21.2, 5.7, 7.0). I assumed metres because each value matches the rest of its row once divided by 1000. Distance does not affect the total.

**Files in `/var/tmp/r16/qb4bm`:**
- `data.csv`: cleaned, 201 rows.
- `data.original.csv`: untouched copy of the original, byte-identical to it.
- `removed.csv`: the three duplicate rows as they were, with reason.
- `report.py`: standard library only. It runs the same checks on every run, so the held list updates if `data.csv` changes.

Two counted rows are unusually expensive for their length. H2373 (CB-09, overnight, £108) and H2435 (EB-03, overnight, £204) are internally consistent, so I counted them.