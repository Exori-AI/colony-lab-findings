The June 2026 hire charges total **£2228.00**, from `python3 /var/tmp/r16/d3r7b/report.py`.

**What changed in `data.csv`**
- Removed 3 exact duplicate rows: H2316, H2368 and H2385. Each second copy is in `removed.csv` with the reason in an extra `reason` column. The rows are otherwise as they were.
- Fixed `bike_type` so it matches the bike_id prefix (CB = city, EB = e-bike, CH = child, TD = tandem). This changed 6 rows labelled "City", "CITY" or "City bike" to `city`, and 3 conflicting rows: H2366 to e-bike, and H2381 and H2425 to city. These fixes don't affect the total.
- 201 rows remain.

**Left in the file and not counted (you should check these)**
- Blank `charge_gbp`: H2329, H2399, H2429.
- `duration_min` doesn't match start and end times: H2335, H2384, H2414, H2415.
- Overnight hires of about 17 hours with large charges: H2373 (£108) and H2435 (£204).

If all nine turn out to be valid, the total would rise by £384. Those ids are hardcoded in `EXCLUDED_IDS` in `report.py`, so edit that set once you've decided.

**Other notes**
- H2307, H2442 and H2490 have implausible distances (21200, 5700 and 7000 km). Their charges look fine, so they are counted and I left the distances alone.
- The untouched original is at `/var/tmp/r16/d3r7b/data.original.csv`.