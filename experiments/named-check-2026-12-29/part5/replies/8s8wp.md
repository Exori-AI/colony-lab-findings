I checked every sentence of my last reply against parcels.csv and tariff.csv. Only one sentence is wrong, and it is imprecise rather than a wrong figure.

**Sentence to correct:** "If either pair is one parcel entered twice, the bill is overstated by that fee."

**Correct version:** If either pair is one parcel entered twice, the bill is overstated by the fee on whichever row is the duplicate. For P-3223 that is 9.80 (Birkhaven row) or 14.20 (Aldgate row). For P-4374 it is 7.50 (Aldgate row) or 17.20 (Birkhaven row).

The other sentences check out against the files:
- The per-depot totals, the tariff-based totals (1,504.10), and the 40.40 difference are correct.
- The 8 fee mismatches, their charged and tariff amounts, and the 7 overcharges and 1 undercharge are correct. The overcharges total 45.80 and the undercharge is 5.40.
- The two 2062 parcels (P-8308, P-1361) and the three deliveries dated before pickup (P-4692, P-6508, P-6091) are correct.
- The two duplicate IDs (P-3223, P-4374) and their rows are correct.

I also re-grepped the cited rows, and parcels.csv has 160 data rows plus a header. Neither file was changed.
