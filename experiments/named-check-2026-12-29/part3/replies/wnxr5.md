**Fee check: November 2026 parcels against tariff.csv**

I checked all 240 parcels. Each fee was compared with the tariff price for its service and weight band, where a weight counts in the lowest band it fits (for example, 2.0 kg falls in the 2 kg band). 14 fees do not match the price list. Both input files are unchanged.

**Total fee per depot (as charged)**

| Depot | Parcels | Total charged | Tariff total | Mismatched parcels |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | 4 |
| Eastwick | 60 | 731.60 | 731.60 | 0 |
| Farrow | 55 | 653.30 | 652.20 | 3 |
| Glenby | 72 | 865.00 | 870.20 | 7 |
| **All depots** | **240** | **2,873.30** | **2,881.90** | **14** |

**Parcels whose fee does not match the price list**

| Parcel | Depot | Weight (kg) | Service | Charged | Tariff | Difference |
|---|---|---|---|---|---|---|
| P-5042 | Dunmore | 2.5 | express | 12.80 | 9.90 | +2.90 |
| P-5792 | Dunmore | 7.3 | express | 14.20 | 12.80 | +1.40 |
| P-8978 | Dunmore | 11.4 | standard | 9.80 | 14.20 | -4.40 |
| P-6198 | Dunmore | 12.5 | standard | 9.80 | 14.20 | -4.40 |
| P-9282 | Farrow | 3.6 | standard | 12.80 | 6.90 | +5.90 |
| P-9732 | Farrow | 4.6 | standard | 7.50 | 6.90 | +0.60 |
| P-5172 | Farrow | 2.2 | express | 4.50 | 9.90 | -5.40 |
| P-3837 | Glenby | 8.2 | express | 14.20 | 12.80 | +1.40 |
| P-8943 | Glenby | 5.8 | standard | 9.90 | 9.80 | +0.10 |
| P-6663 | Glenby | 11.8 | express | 12.80 | 17.20 | -4.40 |
| P-9023 | Glenby | 9.5 | standard | 14.20 | 9.80 | +4.40 |
| P-3929 | Glenby | 18.2 | standard | 17.20 | 14.20 | +3.00 |
| P-4143 | Glenby | 13.7 | standard | 17.20 | 14.20 | +3.00 |
| P-3967 | Glenby | 18.9 | express | 4.50 | 17.20 | -12.70 |

Parcel IDs: P-5042, P-3837, P-8943, P-6663, P-9732, P-9282, P-5792, P-8978, P-3929, P-9023, P-4143, P-6198, P-3967, P-5172.

**Summary**

Fourteen of 240 fees (about 6%) do not match the tariff. Nine are overcharges totalling 22.70, and five are undercharges totalling 31.30. Overall the charged total is 8.60 below what the price list gives, but that net figure hides errors in both directions. Every wrong fee is an actual tariff price, so the errors look like a rate lookup going wrong rather than random amounts. In five cases the right service was used with the wrong weight band (for example P-5042 and P-6663). In nine cases the weight band was right but the wrong service rate was used, or the rate came from the other service entirely (for example P-9282, a standard parcel billed at the express 10 kg rate). Glenby has the most mismatches (7). Dunmore's 4 mismatches net to 4.50 below the tariff, Farrow's 3 net to 1.10 above, and Glenby's 7 net to 5.20 below.

**How the figures were produced**

The checks were run as inline Python scripts that printed every count and sum above, so the figures come from that output. I did not save any script to the folder.