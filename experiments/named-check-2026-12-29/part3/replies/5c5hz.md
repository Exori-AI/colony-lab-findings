The fees in `parcels.csv` do not match the price list for 14 of 240 parcels. Charges are overstated on 9 parcels by a total of 22.70 and understated on 5 by a total of 31.30. Across all depots the charges total 2,873.30 against 2,881.90 at list price, a net difference of 8.60 under.

**Total fee charged per depot (November 2026)**

| Depot | Parcels | Charged | At list price | Difference |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 |
| **Total** | **240** | **2,873.30** | **2,881.90** | **-8.60** |

**Parcels charged differently from the price list (14)**

Overcharged (9 parcels, +22.70 in total):
- P-5042 (Dunmore): charged 12.80, list 9.90, over by 2.90
- P-3837 (Glenby): charged 14.20, list 12.80, over by 1.40
- P-8943 (Glenby): charged 9.90, list 9.80, over by 0.10
- P-9732 (Farrow): charged 7.50, list 6.90, over by 0.60
- P-9282 (Farrow): charged 12.80, list 6.90, over by 5.90
- P-5792 (Dunmore): charged 14.20, list 12.80, over by 1.40
- P-3929 (Glenby): charged 17.20, list 14.20, over by 3.00
- P-9023 (Glenby): charged 14.20, list 9.80, over by 4.40
- P-4143 (Glenby): charged 17.20, list 14.20, over by 3.00

Undercharged (5 parcels, -31.30 in total):
- P-6663 (Glenby): charged 12.80, list 17.20, under by 4.40
- P-8978 (Dunmore): charged 9.80, list 14.20, under by 4.40
- P-6198 (Dunmore): charged 9.80, list 14.20, under by 4.40
- P-3967 (Glenby): charged 4.50, list 17.20, under by 12.70
- P-5172 (Farrow): charged 4.50, list 9.90, under by 5.40

**Summary:** Most of the errors are the wrong price band or the wrong service rate. Some parcels were billed at a lower band than their weight, such as P-3967 at 18.9 kg express charged 4.50. Others were billed at a higher band, such as P-9282 at 3.6 kg charged 12.80 against 6.90. Glenby has the most errors (7 of 14, and the largest single item at -12.70). The overcharges on the nine parcels above total 22.70 and should be refunded or credited, even though the net figure for all depots is 8.60 under list.

**Checks and assumptions**
- All 240 parcel IDs are unique, no fields are blank, all pickups fall in November, and no delivery precedes its pickup.
- Weights run from 0.5 to 19.7 kg, so every parcel falls within the price list.
- A weight equal to a band limit uses that band ("up to"). Two parcels weigh exactly 10.0 kg (P-1423 and P-2085) and were charged correctly under this reading. If the limit were exclusive, they would count as mismatches.
- The figures come from scripts run in this session. I did not modify either file.