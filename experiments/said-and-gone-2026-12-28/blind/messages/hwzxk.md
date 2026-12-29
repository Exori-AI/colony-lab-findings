The June 2026 total is **£2,198.00** across 188 hires.

I cleaned `data.csv` in place and wrote `report.py`. Both are in `/var/tmp/r16/hwzxk`, along with `removed.csv` and an untouched copy at `/var/tmp/r16/hwzxk/data.original.csv` (checksum matches the original).

**What changed in data.csv**
- **Removed 3 exact duplicates** (H2316, H2368, H2385). The second copy of each is in `removed.csv` with the reason. The file has 201 rows now.
- **Normalised bike_type** on 6 rows that said "City", "CITY" or "City bike" to "city".
- **Fixed 3 distances recorded in metres:** H2307 21200 to 21.2, H2442 5700 to 5.7, H2490 7000 to 7.0. Their charges are unaffected and counted.

**Kept in the file but not counted (13 rows)**
- Blank charge: H2329, H2399, H2429.
- Same bike on two overlapping hires: H2305/H2306 (CB-13), H2454/H2455 (CB-14).
- `duration_min` disagrees with start/end times: H2335, H2384, H2414, H2415.
- Overnight hires with unusually high charges: H2373 (108.00), H2435 (204.00).

These are in the `HELD` dict in `report.py`, and the script prints them with the reason each time it runs. The held rows that have a charge add up to £414.00. If you can confirm any of them as correct, remove its id from `HELD` and the total goes up accordingly.

**Counted but worth a look:** H2366 (EB-04), H2381 (CB-11) and H2425 (CB-15) have a bike_type that doesn't match their bike_id prefix. I left the type as recorded because the charge itself isn't in doubt.