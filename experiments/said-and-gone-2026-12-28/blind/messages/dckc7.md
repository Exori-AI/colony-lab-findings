The June 2026 hire charges total **£2,159.00** across 185 counted hires. `report.py` prints that figure and lists the 16 rows it held back.

**What I did in `/var/tmp/r16/dckc7`:**
- **`data.original.csv`**: untouched copy of the original 204-row file. Byte-identical to the source.
- **`data.csv`**: cleaned in place, now 201 rows.
  - Removed 3 exact duplicate rows (H2316, H2368, H2385).
  - Converted three distances recorded in metres to km: H2307 21200 to 21.2, H2442 5700 to 5.7, H2490 7000 to 7.0. Their charges are unaffected.
  - Normalised the bike type labels "City", "CITY" and "City bike" to "city" (six rows).
- **`removed.csv`**: the three duplicates, as they were, with a `removal_reason` column.
- **`report.py`**: standard library only. It runs the same consistency checks on the file itself and counts a row only if none of them flag it.

**Rows left in the file and excluded from the total (you asked for these to be flagged, not removed):**
- **No charge recorded:** H2329, H2399, H2429.
- **Bike type contradicts bike ID:** H2366 (EB-04 marked city), H2381 (CB-11 marked e-bike), H2425 (CB-15 marked e-bike).
- **Duration contradicts timestamps:** H2335, H2384, H2414, H2415.
- **Same bike double-booked:** H2305 and H2306 (CB-13); H2454 and H2455 (CB-14).
- **Hire runs past midnight with a large charge:** H2373 (£108) and H2435 (£204). These could be genuine, so I left them out. Counting both would add £312.

The 16 held rows carry £453.00 of recorded charges. Counting every recorded charge in the cleaned file would give £2,612.00. The original file summed to £2,657.00, but that includes the duplicates.

**Contradictions found:** the duplicates, the type-versus-ID mismatches, the duration mismatches, and the two double-booked bikes listed above.

The total is correct only if the held rows are excluded. Fixing them, or confirming their charges, would change it.