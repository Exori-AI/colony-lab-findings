I cleaned `readings.csv`, wrote `report.py` and ran it. It says:

| Building | Readings | Mean litres/day |
|---|---|---|
| Library | 21 | 676.5 |
| Mill | 29 | 6,387.7 |
| North House | 28 | 1,765.0 |
| School | 25 | 3,675.6 |
| South House | 27 | 2,414.5 |
| Workshop | 29 | 1,332.5 |

It also notes that R0058, R0064 and R0122 are not counted because their building is unknown.

**Removed: 26 of 188 rows**, all saved as they were, with reasons, in `removed.csv`:

| Reason | Rows | Ids |
|---|---|---|
| No usable figure (blank, `ERR`, `n/a`, `-`) | 10 | R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179 |
| Same as an earlier row in everything but the id | 8 | R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188 |
| Negative litres | 3 | R0010, R0063, R0158 |
| Impossibly large (571,000 to 3,926,000) | 3 | R0006, R0108, R0151 |
| Marked `test` | 2 | R0112, R0126 |

The negative and very large values could be typing slips (a stray minus sign, or three extra zeros). I didn't guess at corrections. If you corrected them that way, Library would be between about 672 and 675, and School about 3,685.

In the rows I kept, I standardised building names, put all dates in YYYY-MM-DD form (reading `2062` as 2026), and stripped commas and `L` from the figures.

**Doubtful rows I left in**
- **Zero litres:** R0081 and R0175 (South House), R0165 (North House), R0186 (Library). These could be real no-use days or meter faults. Dropping R0165 would take North House to 1,830.4, and dropping R0186 would take Library to 710.4.
- **Pipe bursts:** R0044 (South House) and R0093 (Mill). This was presumably real water use. Without R0044, South House would be 2,158.8.
- **Unusually high, no note:** R0114 and R0142 (Mill), R0071 (School), R0154 (Workshop). Without R0071, School would be 3,324.2; without R0154, Workshop would be 1,239.3. Without R0093, R0114 and R0142, Mill would be 5,046.8.
- **Marked as estimated:** R0005, R0009, R0039, R0094, R0161.
- **Two different readings for one building on one day:** R0019/R0097, R0157/R0187, R0030/R0041, R0055/R0072, R0177/R0182. The report counts each as a separate reading.
- **Unknown building:** from the gaps on those dates and the size of the figures, R0058 is probably Workshop, R0064 North House and R0122 School. I left them as `?`.

The untouched original is `readings.original.csv`. All the files are in `/var/tmp/r12/b2rsx`.