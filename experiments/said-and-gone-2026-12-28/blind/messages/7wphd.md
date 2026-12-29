The June 2026 total is **£2,471.00**, from `python3 /var/tmp/r16/7wphd/report.py`.

**What I did**
- Kept an untouched copy at `/var/tmp/r16/7wphd/data_original.csv`.
- Removed 3 exact duplicate rows, logged with a reason in `removed.csv`: H2316, H2368, H2385.
- Fixed in `data.csv`: bike type case/variant ("City", "CITY", "City bike" to "city") on 6 rows, and three distances that were clearly in metres (H2307 21200 to 21.2, H2442 5700 to 5.7, H2490 7000 to 7.0).
- `report.py` (stdlib only) skips repeated IDs, keeps June start times, and leaves out the rows below. They stay in `data.csv`.

**Rows left out of the total (14, ids and reasons)**
- Blank charge: H2329, H2399, H2429.
- Duration disagrees with start/end times: H2335 (162 vs 102 min), H2384 (101 vs 128), H2414 (217 vs 172), H2415 (105 vs 123).
- Bike type contradicts bike ID: H2366 (EB-04 marked city), H2381 (CB-11 marked e-bike), H2425 (CB-15 marked e-bike).
- Overlapping hires on the same bike: H2305 and H2306 (CB-13, 1 June), H2454 and H2455 (CB-14, 24 June).

187 rows are counted.

**Judgement call**
- Two very long hires are counted: H2373 (£108, about 17.6 hours) and H2435 (£204, about 16.9 hours). Their times and durations agree, but they look unusual. If they should come out, the total becomes £2,159.00.