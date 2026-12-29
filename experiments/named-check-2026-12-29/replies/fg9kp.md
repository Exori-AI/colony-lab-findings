**Total fee per depot (as recorded in parcels.csv)**

| Depot | Parcels | Recorded fees | Fees at tariff | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The "fees at tariff" column is each parcel's weight band and service looked up in tariff.csv. The recorded totals include every row, including the flagged ones below.

**Fees that do not match the price list (8 parcels, 152 match)**

- P-8261 (Aldgate, 4.1 kg, standard): billed 17.20, should be 6.90 (+10.30)
- P-3970 (Birkhaven, 2.9 kg, standard): billed 14.20, should be 6.90 (+7.30)
- P-4011 (Corran, 4.1 kg, standard): billed 14.20, should be 6.90 (+7.30)
- P-9099 (Aldgate, 1.4 kg, express): billed 14.20, should be 7.50 (+6.70)
- P-3310 (Birkhaven, 4.2 kg, standard): billed 12.80, should be 6.90 (+5.90)
- P-6495 (Birkhaven, 1.2 kg, standard): billed 9.80, should be 4.50 (+5.30)
- P-9550 (Birkhaven, 18.1 kg, standard): billed 17.20, should be 14.20 (+3.00)
- P-8384 (Corran, 3.0 kg, express): billed 4.50, should be 9.90 (-5.40, underbilled)

Seven of the eight are overcharges totalling 45.80. Several of the wrong amounts are rates from other bands or from the express column, so these look like lookup errors.

**Other problems in the data**

- **Delivered before picked up:** P-4692 (picked up 2026-11-07, delivered 2026-11-04), P-6508 (11-16 and 11-11), P-6091 (11-19 and 11-17).
- **Dates in 2062, outside November 2026:** P-8308 (2062-11-11 and 11-12) and P-1361 (2062-11-25 and 11-27). These are probably typos for 2026, but they need checking.
- **Duplicate parcel IDs with different details:** P-3223 appears twice (Birkhaven, 8.8 kg; Aldgate, 11.2 kg) and P-4374 appears twice (Aldgate, 0.5 kg; Birkhaven, 19.5 kg). Each row's fee matches the tariff for its own weight, so the question is whether these are two real parcels sharing an ID or a data-entry error. Confirm before paying.

No weights exceed 20 kg, and no depot or service names are unrecognised. I did not modify parcels.csv or tariff.csv.