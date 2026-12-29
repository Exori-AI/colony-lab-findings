**Bottom line:** The billed total is 1,544.50. Eight fees don't match the price list, and the net overbilling is 40.40. Three further problems need checking before paying: two reused parcel IDs and three delivery-before-pickup records, plus two records dated 2062. I did not change either file.

**Total fee per depot (as billed)**

| Depot | Parcels | Billed | Per price list | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

**Fees that don't match the price list (8)**

Each fee was checked against the weight band (up to and including the band limit) and the service column.

- P-8261 (Aldgate): standard, 4.1 kg. Should be 6.90, billed 17.20 (+10.30).
- P-9099 (Aldgate): express, 1.4 kg. Should be 7.50, billed 14.20 (+6.70).
- P-3970 (Birkhaven): standard, 2.9 kg. Should be 6.90, billed 14.20 (+7.30).
- P-6495 (Birkhaven): standard, 1.2 kg. Should be 4.50, billed 9.80 (+5.30).
- P-9550 (Birkhaven): standard, 18.1 kg. Should be 14.20, billed 17.20 (+3.00).
- P-3310 (Birkhaven): standard, 4.2 kg. Should be 6.90, billed 12.80 (+5.90).
- P-4011 (Corran): standard, 4.1 kg. Should be 6.90, billed 14.20 (+7.30).
- P-8384 (Corran): express, 3.0 kg. Should be 9.90, billed 4.50 (−5.40, underbilled).

Overcharges total 45.80 and the one undercharge is 5.40, giving the net 40.40.

**Other problems**

- **Duplicate parcel IDs:**
  - P-3223 appears twice: Birkhaven (8.8 kg) and Aldgate (11.2 kg), both picked up 2026-11-06.
  - P-4374 appears twice: Aldgate (0.5 kg) and Birkhaven (19.5 kg), both picked up 2026-11-17.
  - Both rows of each pair carry correct fees, so I can't tell from the data whether these are two parcels with a reused ID or one parcel recorded twice. Both are included in the totals above.
- **Delivered before picked up:** P-4692 (picked 11-07, delivered 11-04), P-6508 (picked 11-16, delivered 11-11), P-6091 (picked 11-19, delivered 11-17).
- **Year 2062:** P-8308 (2062-11-11 to 2062-11-12) and P-1361 (2062-11-25 to 2062-11-27). These are almost certainly 2026 typos. Their fees are correct for their weights.

Files reviewed: `/tmp/nc/vzp69/parcels.csv` (160 rows) and `/tmp/nc/vzp69/tariff.csv`.