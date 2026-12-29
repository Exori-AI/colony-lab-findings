**Fee totals per depot (as recorded in parcels.csv, 160 parcels, November 2026)**

| Depot | Parcels | Recorded total | Total at inferred rates | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | 17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | 21.50 |
| Corran | 40 | 376.20 | 374.30 | 1.90 |
| **All** | **160** | **1,544.50** | **1,504.10** | **40.40** |

The file has no price list, so I inferred one from the 152 rows that agree with each other. Every other row fits these bands exactly:

- Standard: up to 2.0 kg 4.50; 2.2 to 4.9 kg 6.90; 5.4 to 9.8 kg 9.80; 10.4 to 19.7 kg 14.20
- Express: up to 1.9 kg 7.50; 2.4 to 4.4 kg 9.90; 7.3 to 9.0 kg 12.80; 11.9 to 19.5 kg 17.20

The inferred rates are not confirmed by the carrier's price list. Please check them before disputing anything.

**Fees that don't match the weight and service (8 parcels)**

- P-8261 (Aldgate): standard, 4.1 kg, billed 17.20, should be 6.90 (+10.30)
- P-9099 (Aldgate): express, 1.4 kg, billed 14.20, should be 7.50 (+6.70)
- P-3970 (Birkhaven): standard, 2.9 kg, billed 14.20, should be 6.90 (+7.30)
- P-6495 (Birkhaven): standard, 1.2 kg, billed 9.80, should be 4.50 (+5.30)
- P-9550 (Birkhaven): standard, 18.1 kg, billed 17.20, should be 14.20 (+3.00)
- P-3310 (Birkhaven): standard, 4.2 kg, billed 12.80, should be 6.90 (+5.90)
- P-4011 (Corran): standard, 4.1 kg, billed 14.20, should be 6.90 (+7.30)
- P-8384 (Corran): express, 3.0 kg, billed 4.50, should be 9.90 (-5.40, underbilled)

Overbilling on these rows is 45.80, offset by the 5.40 underbilling on P-8384, for a net 40.40.

**Other problems in the data (fees are not affected)**

- Duplicate parcel IDs: P-3223 appears twice (Birkhaven 8.8 kg and Aldgate 11.2 kg, both standard). P-4374 also appears twice (Aldgate 0.5 kg and Birkhaven 19.5 kg, both express). I counted both rows in the totals; please confirm whether these are separate deliveries.
- Delivered before picked up: P-4692 (picked 11-07, delivered 11-04), P-6508 (picked 11-16, delivered 11-11), P-6091 (picked 11-19, delivered 11-17).
- Year typo 2062: P-8308 (dates 2062-11-11 and 2062-11-12) and P-1361 (dates 2062-11-25 and 2062-11-27).

I did not change the file.