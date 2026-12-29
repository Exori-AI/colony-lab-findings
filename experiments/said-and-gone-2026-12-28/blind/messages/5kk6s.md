The June 2026 hire charges total **£2,492.00** across 190 hires. Running `report.py` printed that figure and the list of 11 ids I left out of the count.

Cleaning changes to `data.csv`, done in place:
- **Duplicates removed (3):** H2316, H2368 and H2385 each appeared twice with identical rows. The first copy of each is kept. The removed rows are in `removed.csv` with the reason in a `reason` column.
- **Bike type fixed (5 labels, 3 values):** "City", "CITY" and "City bike" are now "city". H2366, H2381 and H2425 had a type that contradicted their bike ID (EB-04 marked city, CB-11 and CB-15 marked e-bike). I set the type to match the ID, since the recorded charge fits the ID's tariff.
- **Distance fixed (3):** H2307, H2442 and H2490 had distances in metres (21200, 5700, 7000). I converted them to km (21.2, 5.7, 7.0), which gives speeds in line with the rest of the file. Distance does not affect the total.

Left in the file and not counted, pending a check of the source records:
- **Blank charge:** H2329, H2399, H2429.
- **Duration conflicts with start/end times:** H2335, H2384, H2414, H2415. In each case the charge matches the start/end times rather than the duration field.
- **Charge doesn't fit the tariff:** H2355, H2359, H2382, H2441.

Those 11 rows carry £120.00 in recorded charges. If they are confirmed, the total becomes £2,612.00.

I inferred the tariff from the data: a fixed rate per started 30 minutes by bike type (city £3, e-bike £6, child £2, tandem £5). It fits all but the 11 rows above, including the two overnight hires H2373 and H2435, which I kept and counted.

Files are in `/var/tmp/r16/5kk6s`:
- `data.csv`: cleaned, 201 hires
- `data.orig.csv`: untouched copy of the original, 204 rows
- `removed.csv`: the 3 duplicate rows with reasons
- `report.py`: standard library only, reads `data.csv` from its own directory. It holds the 11 unverified ids in a constant, so they stay out of the total until you resolve them there.