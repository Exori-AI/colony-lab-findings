**Total fee per depot, November 2026 (160 parcels)**

| Depot | Billed (fee column) | Tariff-expected | Difference |
|---|---|---|---|
| Aldgate | 575.00 | 558.00 | +17.00 |
| Birkhaven | 593.30 | 571.80 | +21.50 |
| Corran | 376.20 | 374.30 | +1.90 |
| **Total** | **1,544.50** | **1,504.10** | **+40.40** |

I recomputed each fee from tariff.csv using the weight band (up to and including 2, 5, 10, or 20 kg) and the service (standard or express). The totals above use the billed fee column. The tariff column shows what the price list implies.

**Fees that don't match the tariff (8 parcels)**

- Aldgate
  - P-8261: billed 17.20, tariff 6.90 (4.1 kg standard), overcharged 10.30
  - P-9099: billed 14.20, tariff 7.50 (1.4 kg express), overcharged 6.70
- Birkhaven
  - P-3970: billed 14.20, tariff 6.90 (2.9 kg standard), overcharged 7.30
  - P-6495: billed 9.80, tariff 4.50 (1.2 kg standard), overcharged 5.30
  - P-3310: billed 12.80, tariff 6.90 (4.2 kg standard), overcharged 5.90
  - P-9550: billed 17.20, tariff 14.20 (18.1 kg standard), overcharged 3.00
- Corran
  - P-4011: billed 14.20, tariff 6.90 (4.1 kg standard), overcharged 7.30
  - P-8384: billed 4.50, tariff 9.90 (3.0 kg express), undercharged 5.40

Seven parcels were overcharged by 40.40 in total, and one was undercharged by 5.40.

**Other problems in the data**

- Year 2062: P-8308 (Aldgate, 2062-11-11 and 2062-11-12) and P-1361 (Corran, 2062-11-25 and 2062-11-27). These are probably typos for 2026. Their fees are consistent with the tariff.
- Delivered before pickup: P-4692 (Aldgate, picked up 11-07, delivered 11-04), P-6508 (Aldgate, 11-16 to 11-11), P-6091 (Birkhaven, 11-19 to 11-17).
- Duplicate parcel IDs at two depots: P-3223 (Birkhaven and Aldgate) and P-4374 (Aldgate and Birkhaven). Each ID appears with different weights, so one of each pair may be a wrong ID. Both rows are included in the totals.

I assumed the weight bands include their upper limit, so 2.0 kg falls in the 2 kg band. I did not modify either file.