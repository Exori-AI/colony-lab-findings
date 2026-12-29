The June 2026 hire charges total **£2,270.00** across 192 hires. Running `report.py` printed that figure.

**What I did in /var/tmp/r16/hzxx4**
- **Copy:** `data_original.csv` is an untouched copy of the original file.
- **Removed (3 rows, in `removed.csv` with a reason column):** H2316, H2368 and H2385 each appeared twice with identical content. I removed the second copy of each.
- **Fixed in place:**
  - Distances were entered in metres for H2307, H2442 and H2490 (21200, 5700, 7000). I changed them to 21.2, 5.7 and 7.0 km.
  - Six `bike_type` values were in other capitalisation or wording ("City", "CITY", "City bike"). I changed them to `city`.
- **On hold (9 rows, kept in `data.csv`, not counted):**
  - Blank charge: H2329, H2399, H2429.
  - Same bike booked over the same time: H2305 and H2306 (CB-13), H2454 and H2455 (CB-14). One of each pair must be wrong, and I can't tell which.
  - Overnight hires of about 17 hours charged far above anything else on the tariff: H2373 (£108) and H2435 (£204). I couldn't tell whether these are genuine.
- **`report.py`:** standard library only. It sums `charge_gbp` for June 2026, skips the nine held IDs and any blank charges, and drops duplicate IDs. The held IDs are a hard-coded list, so update it if you resolve any of them.

**Counted but worth checking:** these rows are in the £2,270, because the hire and its charge look plausible.
- Duration doesn't match the start and end times: H2335, H2384, H2414, H2415.
- The bike type doesn't match the bike ID: H2366, H2381, H2425.

**If the nine held rows were all counted:** the total would be £2,612.00 (£342.00 more). The three blank-charge rows would still add nothing, since their charges are unknown.