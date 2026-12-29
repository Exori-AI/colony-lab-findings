**Totals per depot (as billed in parcels.csv, all 160 rows)**

| Depot | Parcels | Billed total | Total at tariff rates | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | billed 17.00 too high |
| Birkhaven | 57 | 593.30 | 571.80 | billed 21.50 too high |
| Corran | 40 | 376.20 | 374.30 | billed 1.90 too high |
| **Total** | **160** | **1,544.50** | **1,504.10** | **net 40.40 too high** |

The tariff figures apply tariff.csv to each parcel's weight and service, with band limits inclusive (a 2.0 kg parcel falls in the 2 kg band). The net 40.40 is 45.80 of overcharges less one 5.40 undercharge.

**Fee errors (billed fee does not match tariff.csv)**

Overcharged:
- P-8261 (Aldgate): standard, 4.1 kg, billed 17.20, should be 6.90 (+10.30)
- P-9099 (Aldgate): express, 1.4 kg, billed 14.20, should be 7.50 (+6.70)
- P-3970 (Birkhaven): standard, 2.9 kg, billed 14.20, should be 6.90 (+7.30)
- P-6495 (Birkhaven): standard, 1.2 kg, billed 9.80, should be 4.50 (+5.30)
- P-3310 (Birkhaven): standard, 4.2 kg, billed 12.80, should be 6.90 (+5.90)
- P-9550 (Birkhaven): standard, 18.1 kg, billed 17.20, should be 14.20 (+3.00)
- P-4011 (Corran): standard, 4.1 kg, billed 14.20, should be 6.90 (+7.30)

Undercharged:
- P-8384 (Corran): express, 3.0 kg, billed 4.50, should be 9.90 (-5.40)

**Other problems**

- Delivered before picked up:
  - P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04
  - P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11
  - P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17
- Wrong year: P-8308 (Aldgate) and P-1361 (Corran) are dated 2062 instead of 2026. They are included in the totals above.
- Duplicate parcel IDs, each recorded at two depots with different details:
  - P-3223: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20)
  - P-4374: Aldgate (0.5 kg, 7.50) and Birkhaven (19.5 kg, 17.20)

  All four rows are included in the totals. If only one row of each pair is a real delivery, remove the other: Birkhaven loses 9.80 (P-3223), Aldgate loses 14.20 (P-3223) and 7.50 (P-4374), and Birkhaven loses 17.20 (P-4374).

I did not modify either file.