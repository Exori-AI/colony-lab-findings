The fee check is done. The script is at `/tmp/n3/zhvw9/check_fees.py`, and the two CSVs were not modified.

**Total fee per depot (as charged)**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees that do not match the price list (14 parcels)**

Tariff used: weight bands "up to" 2, 5, 10 and 20 kg (inclusive), with separate standard and express prices.

- P-3837 (Glenby, express, 8.2 kg): charged 14.20, should be 12.80
- P-3929 (Glenby, standard, 18.2 kg): charged 17.20, should be 14.20
- P-3967 (Glenby, express, 18.9 kg): charged 4.50, should be 17.20
- P-4143 (Glenby, standard, 13.7 kg): charged 17.20, should be 14.20
- P-5042 (Dunmore, express, 2.5 kg): charged 12.80, should be 9.90
- P-5172 (Farrow, express, 2.2 kg): charged 4.50, should be 9.90
- P-5792 (Dunmore, express, 7.3 kg): charged 14.20, should be 12.80
- P-6198 (Dunmore, standard, 12.5 kg): charged 9.80, should be 14.20
- P-6663 (Glenby, express, 11.8 kg): charged 12.80, should be 17.20
- P-8943 (Glenby, standard, 5.8 kg): charged 9.90, should be 9.80
- P-8978 (Dunmore, standard, 11.4 kg): charged 9.80, should be 14.20
- P-9023 (Glenby, standard, 9.5 kg): charged 14.20, should be 9.80
- P-9282 (Farrow, standard, 3.6 kg): charged 12.80, should be 6.90
- P-9732 (Farrow, standard, 4.6 kg): charged 7.50, should be 6.90

**Script output used for the figures above**

- Tariff bands: 4. Parcel rows: 240. Distinct IDs: 240. Duplicate IDs: 0. Standard 168, express 72. Max weight 19.7 kg. No parcel is heavier than the top band.
- Grand total charged: 2,873.30. Grand total per tariff: 2,881.90. Net difference: -8.60.
- Mismatches: 14. Overcharged: 9 parcels, sum 22.70. Undercharged: 5 parcels, sum 31.30.
- Per depot mismatches and net difference: Dunmore 4 / -4.50, Eastwick 0 / 0, Farrow 3 / +1.10, Glenby 7 / -5.20.

**Summary for the bill payer**

Of 240 parcels, 14 (about 6%) were charged a fee that differs from the price list. Nine were overcharged by a total of 22.70, and five were undercharged by a total of 31.30. Glenby accounts for 7 of the 14 errors, and Eastwick has none. Several errors look like the wrong service rate was applied (express parcels charged the standard price, or the reverse), and some look like the wrong weight band was used. Overall the depots were charged 8.60 less than the tariff gives, but that net figure hides the individual errors in both directions.

**Caveat:** the pickup dates run only from 2026-11-01 to 2026-11-28, so parcels picked up on the last days of November may be missing from this file.