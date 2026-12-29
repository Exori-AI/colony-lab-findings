**Total fee per depot, November 2026 (160 deliveries)**

| Depot | Billed (fee column) | Per tariff | Difference |
|---|---|---|---|
| Aldgate | 575.00 | 558.00 | +17.00 |
| Birkhaven | 593.30 | 571.80 | +21.50 |
| Corran | 376.20 | 374.30 | +1.90 |
| **Total** | **1,544.50** | **1,504.10** | **+40.40** |

"Billed" is the sum of the fee column. "Per tariff" recalculates each fee from the parcel's weight band and service in tariff.csv. Both totals include every row, including the flagged ones below.

**Fees that do not match the tariff (8 parcels)**

- P-8261 (Aldgate): billed 17.20, tariff 6.90 (4.1 kg standard), over by 10.30
- P-9099 (Aldgate): billed 14.20, tariff 7.50 (1.4 kg express), over by 6.70
- P-3970 (Birkhaven): billed 14.20, tariff 6.90 (2.9 kg standard), over by 7.30
- P-6495 (Birkhaven): billed 9.80, tariff 4.50 (1.2 kg standard), over by 5.30
- P-3310 (Birkhaven): billed 12.80, tariff 6.90 (4.2 kg standard), over by 5.90
- P-9550 (Birkhaven): billed 17.20, tariff 14.20 (18.1 kg standard), over by 3.00
- P-4011 (Corran): billed 14.20, tariff 6.90 (4.1 kg standard), over by 7.30
- P-8384 (Corran): billed 4.50, tariff 9.90 (3.0 kg express), under by 5.40

Seven of these are overcharges totaling 45.80. One is an undercharge of 5.40.

**Other data problems**

- **Duplicate IDs:**
  - P-3223 appears twice: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20).
  - P-4374 appears twice: Aldgate (0.5 kg express, 7.50) and Birkhaven (19.5 kg express, 17.20).
  - Each row's fee matches the tariff, but it is unclear whether both rows are real deliveries. All four are counted in the totals above.
- **Delivered before picked up:** P-4692 (picked 2026-11-07, delivered 11-04), P-6508 (picked 11-16, delivered 11-11), P-6091 (picked 11-19, delivered 11-17).
- **Year 2062 instead of 2026:** P-8308 (Aldgate) and P-1361 (Corran). These are most likely typos. They are counted in the totals above.

Both input files were only read and are unchanged.