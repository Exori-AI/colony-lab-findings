**Fee totals per depot (November 2026, 240 parcels)**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees checked against the price list**

Each fee was compared with the tariff band for its weight and service. A weight equal to a band limit (for example 10.0 kg) uses that band. 14 of 240 parcels do not match:

- Dunmore: P-5042, P-5792, P-8978, P-6198
- Eastwick: none
- Farrow: P-9732, P-9282, P-5172
- Glenby: P-3837, P-8943, P-6663, P-3929, P-9023, P-4143, P-3967

Overcharged (9 parcels, +22.70 in total): P-5042, P-3837, P-8943, P-9732, P-9282, P-5792, P-3929, P-9023, P-4143.

Undercharged (5 parcels, -31.30 in total): P-6663, P-8978, P-6198, P-3967, P-5172.

**Summary**

The fees charged total 2,873.30, while the price list gives 2,881.90 for the same parcels, a net difference of -8.60. That net figure hides two separate problems. Nine parcels were charged 22.70 more than the tariff, most notably P-9282 (3.6 kg standard, charged 12.80 instead of 6.90) and P-3929 and P-4143 (charged 17.20 instead of 14.20); these overcharges should be disputed and refunded. Five parcels were charged 31.30 less than the tariff, the largest being P-3967 (18.9 kg express, charged 4.50 instead of 17.20), so the carrier may later try to recover that amount. Eastwick's fees all match the tariff. Dunmore's and Glenby's net differences are -4.50 and -5.20, and Farrow's is +1.10.

I checked the file for duplicate parcel IDs, unknown service types and delivery dates before pickup, and found none. The figures above come from a script that printed every count and sum; it ran from stdin and I did not modify `parcels.csv` or `tariff.csv`.