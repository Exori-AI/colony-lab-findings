**Totals per depot (November 2026, 160 parcels)**

| Depot | Parcels | Fee as recorded | Fee at price-list rate | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | -17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | -21.50 |
| Corran | 40 | 376.20 | 374.30 | -1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **-40.40** |

The "as recorded" column is what the file says. The "price-list rate" column re-prices every parcel from its weight and service, using the table below. I don't have your price list, so I inferred this table from the file. Almost every row fits it exactly, but please confirm it against your contract before paying.

| Weight | Standard | Express |
|---|---|---|
| up to 2.0 kg | 4.50 | 7.50 |
| over 2.0 to 5.0 kg | 6.90 | 9.90 |
| over 5.0 to 10.0 kg | 9.80 | 12.80 |
| over 10.0 to 20.0 kg | 14.20 | 17.20 |

**Problems in the data**

1. **Fees that don't match the rate for their weight and service (8 parcels).** These are the cause of the difference above.
   - P-8261 (Aldgate): 4.1 kg standard, billed 17.20, should be 6.90
   - P-9099 (Aldgate): 1.4 kg express, billed 14.20, should be 7.50
   - P-3970 (Birkhaven): 2.9 kg standard, billed 14.20, should be 6.90
   - P-6495 (Birkhaven): 1.2 kg standard, billed 9.80, should be 4.50
   - P-9550 (Birkhaven): 18.1 kg standard, billed 17.20, should be 14.20
   - P-3310 (Birkhaven): 4.2 kg standard, billed 12.80, should be 6.90
   - P-4011 (Corran): 4.1 kg standard, billed 14.20, should be 6.90
   - P-8384 (Corran): 3.0 kg express, billed 4.50, should be 9.90

   Corran is net under-billed by 1.90 because P-8384 is under-billed and P-4011 is over-billed.

2. **Duplicate parcel IDs (4 rows, 2 IDs).** Each duplicate has a different depot and weight, so they look like different parcels with the same ID.
   - P-3223: Birkhaven, 8.8 kg, 9.80 and Aldgate, 11.2 kg, 14.20
   - P-4374: Aldgate, 0.5 kg express, 7.50 and Birkhaven, 19.5 kg express, 17.20

   Their fees match the rate table, so I included them in the totals. Check whether either ID was billed twice.

3. **Delivered before picked up (3 parcels).** These don't change the fees, but the dates are wrong.
   - P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04
   - P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11
   - P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17

4. **Dates in the year 2062 (2 parcels).** Both look like typos for 2026, and they don't change the fees.
   - P-8308 (Aldgate): 2062-11-11 to 2062-11-12
   - P-1361 (Corran): 2062-11-25 to 2062-11-27

Until the fee errors are checked, I would not pay the recorded totals. The price-list totals are what the fees should be if the table above is correct. The file itself was not changed.