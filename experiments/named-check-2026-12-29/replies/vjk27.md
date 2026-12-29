**Total fee per depot (as recorded in parcels.csv, 160 rows, November 2026)**

| Depot | Parcels | Recorded total | Total at tariff price | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | -17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | -21.50 |
| Corran | 40 | 376.20 | 374.30 | -1.90 |
| **All depots** | **160** | **1,544.50** | **1,504.10** | **-40.40** |

The tariff column corrects only the fee mismatches listed below. The recorded total is what the file says you were charged.

**Fees that do not match the price list (8 parcels)**

Overcharged (recorded fee is higher than the tariff):
- P-8261 (Aldgate): 4.1 kg standard, charged 17.20, tariff 6.90, over by 10.30
- P-3970 (Birkhaven): 2.9 kg standard, charged 14.20, tariff 6.90, over by 7.30
- P-4011 (Corran): 4.1 kg standard, charged 14.20, tariff 6.90, over by 7.30
- P-9099 (Aldgate): 1.4 kg express, charged 14.20, tariff 7.50, over by 6.70
- P-3310 (Birkhaven): 4.2 kg standard, charged 12.80, tariff 6.90, over by 5.90
- P-6495 (Birkhaven): 1.2 kg standard, charged 9.80, tariff 4.50, over by 5.30
- P-9550 (Birkhaven): 18.1 kg standard, charged 17.20, tariff 14.20, over by 3.00

Undercharged:
- P-8384 (Corran): 3.0 kg express, charged 4.50, tariff 9.90, under by 5.40

Overcharges total 45.80 and the one undercharge is 5.40, for a net overcharge of 40.40.

**Other problems in the data**

- Duplicate parcel IDs, each used for two different parcels:
  - P-3223: Birkhaven (8.8 kg) and Aldgate (11.2 kg)
  - P-4374: Aldgate (0.5 kg express) and Birkhaven (19.5 kg express)
  Both entries have correct fees for their weight. Please confirm whether these are two parcels or one parcel entered twice. If it is one parcel, the totals above change.
- Delivery before pickup:
  - P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04
  - P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11
  - P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17
- Wrong year, probably a typo for 2026:
  - P-8308 (Aldgate): picked up and delivered in 2062
  - P-1361 (Corran): picked up and delivered in 2062

I did not modify parcels.csv or tariff.csv.