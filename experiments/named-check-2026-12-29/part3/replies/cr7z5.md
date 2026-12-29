**November 2026 delivery fees by depot**

| Depot | Parcels | Total fee charged | Parcels not matching price list |
|---|---|---|---|
| Dunmore | 53 | 623.40 | 4 |
| Eastwick | 60 | 731.60 | 0 |
| Farrow | 55 | 653.30 | 3 |
| Glenby | 72 | 865.00 | 7 |
| **Total** | **240** | **2,873.30** | **14** |

I checked each fee against the price list using the parcel's weight band (the smallest band whose limit covers its weight) and its service. The price list gives 2,881.90 in total, so the charged total is 8.60 below it.

Parcels that don't match the price list:
- **Overcharged (9 parcels, +22.70 in total):** P-5042 (+2.90), P-3837 (+1.40), P-8943 (+0.10), P-9732 (+0.60), P-9282 (+5.90), P-5792 (+1.40), P-3929 (+3.00), P-9023 (+4.40), P-4143 (+3.00)
- **Undercharged (5 parcels, -31.30 in total):** P-6663 (-4.40), P-8978 (-4.40), P-6198 (-4.40), P-3967 (-12.70), P-5172 (-5.40)

Every wrong amount is a rate that exists in the price list, but for a different weight band or for the other service. This looks like a lookup error in the billing system rather than random mistakes.

**Summary:** 14 of the 240 fees (Dunmore 4, Farrow 3, Glenby 7) do not match the price list. Nine parcels were overcharged by 22.70 in total, the largest being P-9282 at 5.90 over. Five parcels were undercharged by 31.30 in total, the largest being P-3967 at 12.70 under. The net result is 8.60 below the list, but that figure hides the overcharges, so each of the nine should be queried and corrected before the bill is paid. The undercharges are also wrong and may be reissued by the carrier.

Checks: a script printed every count and sum used above, and the parcel data had no duplicate IDs, blank fields, or weights over 20 kg. I ran the script inline and wrote no files. Neither `parcels.csv` nor `tariff.csv` was changed.