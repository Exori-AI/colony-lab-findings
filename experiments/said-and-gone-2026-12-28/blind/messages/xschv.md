**June 2026 hire charges: £2,159.00** from 185 counted hires.

That excludes 16 rows (£453.00 in charges) that I held back because I couldn't tell whether they were right. If they're all genuine, the true total is £2,612.00. Please confirm or correct them.

**Held for review (in data.csv, not counted):**
- **Overlapping hires on the same bike:** H2305 and H2306 (CB-13, 1 June); H2454 and H2455 (CB-14, 24 June).
- **Duration contradicts the timestamps:** H2335, H2384, H2414, H2415.
- **bike_type contradicts bike_id:** H2366 (EB-04 marked "city"), H2381 (CB-11 marked "e-bike"), H2425 (CB-15 marked "e-bike").
- **Overnight hires with very high charges:** H2373 (£108, 12 to 13 June) and H2435 (£204, 21 to 22 June). Every other charge in the log is £42 or less.
- **Missing charge:** H2329, H2399, H2429.

The overnight rule is a judgement call. If those two hires are genuine, add £312 to the total.

**What I changed:**
- **Removed** (in `removed.csv`, with a reason column): three exact duplicates, H2316, H2368 and H2385.
- **Fixed in place:** six bike_type labels (`City`, `CITY`, `City bike`) set to `city`. Three distances recorded in metres were converted to km: H2307 (21200 to 21.2), H2442 (5700 to 5.7) and H2490 (7000 to 7.0). These rows are counted.

**Files in /var/tmp/r16/xschv:**
- `data.csv`: cleaned, 201 rows.
- `data.orig.csv`: untouched copy of the original, read-only.
- `removed.csv`: the three removed rows as they were, plus a `reason` column.
- `report.py`: standard library only. It recalculates the held rows from the data and prints the total, so it still runs correctly if the data changes.