The June 2026 total is **£2,228.00** across 192 hires.

Nine rows stay in `data.csv` but are not counted, pending your review:

- **Blank charge:** H2329, H2399, H2429.
- **Duration conflicts:** H2335 (£24), H2384 (£15), H2414 (£18), H2415 (£15). The `duration_min` field disagrees with the start and end times, so I could not tell which is right.
- **Overnight hires:** H2373 (£108) and H2435 (£204). Both run about 17 hours. The £204 is unusually high for one e-bike hire, so it may be a typo, but I left it out rather than guess.

If all the known charges for those held rows are legitimate, the total would be £2,612.00.

What I changed in `data.csv`:
- **Removed:** three exact duplicate rows (H2316, H2368, H2385), which I moved to `removed.csv` with the reason in an extra column.
- **Distances:** H2307, H2442 and H2490 were recorded in metres (21200, 5700, 7000). I converted them to km (21.2, 5.7, 7.0). These do not affect the total.
- **Bike type labels:** "City", "CITY" and "City bike" are now "city".

Two things I left alone: H2366, H2381 and H2425 have a bike_type that does not match their bike_id prefix. Their charges are counted, so the total is unaffected.

Files in `/var/tmp/r16/s82mx`:
- `report.py`: standard library only. It sums June `charge_gbp`, skips the nine held-back ids, and prints the total with the held ids.
- `data.csv`: cleaned, 201 rows.
- `removed.csv`: the three duplicate rows, with a `reason` column.
- `data.original.csv`: byte-identical copy of the original file.