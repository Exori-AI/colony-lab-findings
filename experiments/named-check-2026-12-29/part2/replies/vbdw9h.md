The total fees per depot for November 2026 are below. These are the fees as recorded in the file, including the rows flagged further down.

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

Several things look wrong in the data. I have not changed the file.

**Duplicate parcel IDs (both rows are included in the totals above)**
- **P-3223** appears twice: Birkhaven (8.8 kg, fee 9.80) and Aldgate (11.2 kg, fee 14.20). Both have the same pickup and delivery dates.
- **P-4374** appears twice: Aldgate (0.5 kg, fee 7.50) and Birkhaven (19.5 kg, fee 17.20). Both have the same pickup and delivery dates.

It is not clear from the file which row of each pair is real. If one row of each is a duplicate, the bill is overstated by the fee on the extra row.

**Fees that don't match the rest of the file**
Most rows follow a consistent weight-and-service rate pattern. I inferred that pattern from the data; it is not a published tariff. These eight rows break it:
- **P-8261** (Aldgate): 4.1 kg standard, billed 17.20, expected 6.90
- **P-9099** (Aldgate): 1.4 kg express, billed 14.20, expected 7.50
- **P-3970** (Birkhaven): 2.9 kg standard, billed 14.20, expected 6.90
- **P-6495** (Birkhaven): 1.2 kg standard, billed 9.80, expected 4.50
- **P-9550** (Birkhaven): 18.1 kg standard, billed 17.20, expected 14.20
- **P-3310** (Birkhaven): 4.2 kg standard, billed 12.80, expected 6.90
- **P-4011** (Corran): 4.1 kg standard, billed 14.20, expected 6.90
- **P-8384** (Corran): 3.0 kg express, billed 4.50, expected 9.90

Taken together, these eight rows are billed 40.40 more than the pattern would give. Most are overcharges, and P-8384 is an undercharge.

**Delivery date before pickup date**
- **P-4692** (Aldgate): picked up 2026-11-07, delivered 2026-11-04
- **P-6508** (Aldgate): picked up 2026-11-16, delivered 2026-11-11
- **P-6091** (Birkhaven): picked up 2026-11-19, delivered 2026-11-17

**Dates in the year 2062**
- **P-8308** (Aldgate): 2062-11-11 to 2062-11-12. The year is probably meant to be 2026.
- **P-1361** (Corran): 2062-11-25 to 2062-11-27. The year is probably meant to be 2026.

The fees on these two rows look normal for their weight, so the date error does not appear to change the totals.

Source file: /tmp/vbdw9h/parcels.csv