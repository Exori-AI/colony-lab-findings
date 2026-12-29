The June 2026 total is **£2,582.00** across 194 hires, from `report.py`.

**Files in /var/tmp/r16/gg4p9**
- `data.original.csv`: untouched copy of the original.
- `data.csv`: cleaned in place, 201 rows.
- `removed.csv`: the 3 rows taken out, as they were, with a `reason` column.
- `report.py`: standard library only.

**What I changed in data.csv**
- **Removed 3 exact duplicates** (second copies of H2316, H2368 and H2385). These are the only rows removed.
- **Fixed `bike_type`** to match the `bike_id` prefix (CB = city, EB = e-bike, CH = child, TD = tandem). This covers the case variants "City", "CITY" and "City bike", plus H2366 (EB-04 labelled city), H2381 (CB-11 labelled e-bike) and H2425 (CB-15 labelled e-bike). The recorded charges match the prefix's tariff in all three.
- **Fixed `distance_km`** where the value was in metres: H2307 (21200 → 21.2), H2442 (5700 → 5.7), H2490 (7000 → 7.0).
- **Fixed `duration_min`** to match the timestamps for H2335, H2384, H2414 and H2415. In each case the recorded charge agrees with the timestamp duration, not the stored value.

**Left in the file but not counted (please check these)**
- **Overlapping hires on the same bike:** H2305 and H2306 (CB-13, 1 June), and H2454 and H2455 (CB-14, 24 June). Each pair overlaps in time, so one of the bike IDs or timestamps is probably wrong, and I can't tell which from the data.
- **Blank charge:** H2329, H2399 and H2429. Excluded because no amount was recorded. If the charges were taken, the tariff suggests £3, £3 and £12, but I haven't assumed that.

**Output of `python3 report.py`**
```
Total June 2026 hire charges: £2582.00 (194 hires)
Not counted (see data.csv):
  H2305: overlapping hire on same bike, unresolved
  H2306: overlapping hire on same bike, unresolved
  H2329: no charge recorded
  H2399: no charge recorded
  H2429: no charge recorded
  H2454: overlapping hire on same bike, unresolved
  H2455: overlapping hire on same bike, unresolved
```

**Things to be aware of**
- Two overnight hires are counted: H2373 (£108, about 17.5 hours) and H2435 (£204, about 17 hours). Their timestamps and charges agree with the tariff, but they're the largest charges by far.
- Four charges don't fit the implied tariff (charged per started 30 minutes: city £3, e-bike £6, tandem £5, child £2): H2355, H2359, H2382 and H2441. They're counted as recorded.
- The `report.py` exclusion list is hardcoded. If the overlapping pairs are resolved, remove them from `UNCERTAIN_OVERLAP`.