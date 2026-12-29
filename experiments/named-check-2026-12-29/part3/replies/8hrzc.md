**Depot totals (fees as recorded, 240 parcels, November 2026)**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees that don't match the price list (14 parcels)**

Each fee was checked against the weight band (the smallest band whose limit is at or above the parcel's weight) and the service column in tariff.csv.

- Overcharged (9): P-5042, P-3837, P-8943, P-9732, P-9282, P-5792, P-3929, P-9023, P-4143
- Undercharged (5): P-6663, P-8978, P-6198, P-3967, P-5172

**Summary for the payer**

Fourteen of the 240 parcels (about 6%) are billed at a fee that doesn't match the price list. Nine are overcharged by a combined 22.70, and five are undercharged by a combined 31.30. The largest single errors are P-9282 (3.6 kg standard, charged 12.80 instead of 6.90, +5.90) and P-3967 (18.9 kg express, charged 4.50 instead of 17.20, -12.70). Several errors look like a wrong weight band or a standard parcel billed at the express rate, or the reverse. The net effect is that the bill is 8.60 below what the tariff gives, which should be 2,881.90 rather than 2,873.30. Because the errors run in both directions, the invoice should be corrected line by line before payment, not settled as a total. The undercharges could also be back-billed later.

Assumptions: the weight limits are inclusive (a 10.0 kg parcel falls in the 10 kg band), and every parcel weighs 20 kg or less, so no parcel falls outside the tariff. Both input files were only read and are unchanged.