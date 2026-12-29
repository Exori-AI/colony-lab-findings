**Fee review, November 2026 deliveries (240 parcels)**

**Total fee per depot (as charged)**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees that do not match the price list (14 parcels)**

| Parcel | Depot | Service | Weight (kg) | Charged | Tariff | Difference |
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

Eastwick has no mismatches. Glenby has 7, Dunmore 4, and Farrow 3.

**Summary of the fee problems**

Of the 240 parcels, 14 (about 6%) were billed at a fee that does not match the tariff. Those 14 were charged 161.40 in total against 170.00 under the price list. Nine parcels were overcharged by 22.70 in total, with P-9282 the largest at 5.90 over. Five parcels were undercharged by 31.30 in total, with P-3967 the largest at 12.70 under. Taken together, the whole bill is 2,873.30 against 2,881.90 at list price, which is 8.60 less than the tariff would give. Several errors look like the wrong band or the wrong service rate was applied, such as express rates on standard parcels (P-9282, P-9732) and standard rates on express parcels (P-5172, P-3967). The bill should be checked against these 14 parcels before payment.

**Method and assumptions**

- Each weight falls into the first tariff band whose "up to" limit it does not exceed (2, 5, 10, or 20 kg). The service column chooses the standard or express rate.
- All weights are 19.7 kg or less, so every parcel falls within the tariff.
- The data is clean: no duplicate parcel IDs, no blank fields, and no delivery before pickup.
- The per-depot totals, counts, and differences above were computed by a script that printed every figure used in this reply. The script ran inline and did not write any files, so neither input file was changed.