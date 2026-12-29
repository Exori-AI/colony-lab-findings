**Fees per depot (November 2026, as recorded in parcels.csv):**

| Depot | Parcels | Recorded fee | Tariff-based fee | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The recorded total is what the file charges. The tariff-based figure recomputes each fee from tariff.csv, using the weight band (up to 2, 5, 10, or 20 kg) and the service column. The 40.40 gap comes from the eight fee mismatches below.

**Problems in the data**

Fee does not match the tariff:
- P-8261 (Aldgate): standard, 4.1 kg, charged 17.20, tariff 6.90 (+10.30)
- P-9099 (Aldgate): express, 1.4 kg, charged 14.20, tariff 7.50 (+6.70)
- P-3970 (Birkhaven): standard, 2.9 kg, charged 14.20, tariff 6.90 (+7.30)
- P-6495 (Birkhaven): standard, 1.2 kg, charged 9.80, tariff 4.50 (+5.30)
- P-3310 (Birkhaven): standard, 4.2 kg, charged 12.80, tariff 6.90 (+5.90)
- P-9550 (Birkhaven): standard, 18.1 kg, charged 17.20, tariff 14.20 (+3.00)
- P-4011 (Corran): standard, 4.1 kg, charged 14.20, tariff 6.90 (+7.30)
- P-8384 (Corran): express, 3.0 kg, charged 4.50, tariff 9.90 (-5.40, undercharged)

Duplicate parcel IDs, each used for two different parcels. Both entries are included in the totals above:
- P-3223: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20)
- P-4374: Aldgate (0.5 kg express, 7.50) and Birkhaven (19.5 kg express, 17.20)

If either pair is one parcel entered twice, the bill is overstated by the smaller fee in that pair (9.80 for P-3223, 7.50 for P-4374).

Delivered before picked up:
- P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04
- P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11
- P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17

Dates in 2062, not 2026:
- P-8308 (Aldgate): 2062-11-11 to 2062-11-12
- P-1361 (Corran): 2062-11-25 to 2062-11-27

The two files in /tmp/ktkcbt were not modified.