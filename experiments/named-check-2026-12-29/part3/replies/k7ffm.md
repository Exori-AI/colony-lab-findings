**Fees per depot (November 2026, 240 parcels, billed fee total 2,873.30)**

| Depot | Parcels | Fee total |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |

**Parcels whose fee does not match the price list (14)**

Each parcel is priced by the smallest weight band that covers its weight, using the standard or express column for its service.

| Parcel | Depot | Service | kg | Billed | Tariff | Difference |
|---|---|---|---|---|---|---|
| P-5042 | Dunmore | express | 2.5 | 12.80 | 9.90 | +2.90 |
| P-3837 | Glenby | express | 8.2 | 14.20 | 12.80 | +1.40 |
| P-8943 | Glenby | standard | 5.8 | 9.90 | 9.80 | +0.10 |
| P-6663 | Glenby | express | 11.8 | 12.80 | 17.20 | -4.40 |
| P-9732 | Farrow | standard | 4.6 | 7.50 | 6.90 | +0.60 |
| P-9282 | Farrow | standard | 3.6 | 12.80 | 6.90 | +5.90 |
| P-5792 | Dunmore | express | 7.3 | 14.20 | 12.80 | +1.40 |
| P-8978 | Dunmore | standard | 11.4 | 9.80 | 14.20 | -4.40 |
| P-3929 | Glenby | standard | 18.2 | 17.20 | 14.20 | +3.00 |
| P-9023 | Glenby | standard | 9.5 | 14.20 | 9.80 | +4.40 |
| P-4143 | Glenby | standard | 13.7 | 17.20 | 14.20 | +3.00 |
| P-6198 | Dunmore | standard | 12.5 | 9.80 | 14.20 | -4.40 |
| P-3967 | Glenby | express | 18.9 | 4.50 | 17.20 | -12.70 |
| P-5172 | Farrow | express | 2.2 | 4.50 | 9.90 | -5.40 |

Glenby has 7 of the 14, Dunmore 4, Farrow 3.

**Summary for the bill payer**

Billed fees for November total 2,873.30, which is 8.60 less than the price list gives (2,881.90). That net figure hides the errors. Nine parcels were overcharged by a total of 22.70, and five were undercharged by a total of 31.30. The largest errors are P-9282 (overcharged 5.90) and P-3967 (undercharged 12.70; an express 18.9 kg parcel billed at the 4.50 rate). The overcharges should be credited back. The undercharges need a decision on whether they are re-billed or written off.

**Method**

A script read both files, checked every row, and printed all the counts and sums used above: 4 tariff bands, 240 parcels, no duplicate IDs, no blank fields, no weights above 20 kg, depot counts and sums, the grand total, the expected total, the net difference, and the 14 mismatches split by direction and depot. Both CSV files were only read. No files were created or changed.