`report.py` is written and run. Each row's litres value is treated as that day's use, so the mean of the litres column per building is the mean daily use.

**Output:**
```
Library: 676.5 litres/day (n=21)
Mill: 6387.7 litres/day (n=29)
North House: 1765.0 litres/day (n=28)
School: 3675.6 litres/day (n=25)
South House: 2414.5 litres/day (n=27)
Workshop: 1332.5 litres/day (n=29)
```

**Files in /var/tmp/r11/np25s:**
- `report.py`: standard library only, reads `readings.csv` from its own directory.
- `readings.csv`: cleaned in place, 159 rows. Building names are normalised, litres are plain integers ("1,933" and "3171 L" are converted), and dates are ISO. CRLF line endings are kept.
- `removed.csv`: 29 removed rows, unchanged from the original with a `reason` column added. I checked that each row matches the original.
- `readings_original.csv`: untouched copy of the original, set read-only.

**Removed (29):**
- Exact duplicates (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- Blank, "ERR", "n/a" or "-" litres (10): R0014, R0056, R0084, R0120, R0145, R0059, R0083, R0118, R0140, R0179.
- Negative litres (3): R0010, R0063, R0158.
- Test entries (2): R0112, R0126.
- Unknown building "?" (3): R0058, R0064, R0122. These can't be assigned to any building.
- Implausible values, about 800–1200x the building median (3): R0006 (571000 Library), R0108 (3926000 School), R0151 (3683000 School). These look like mL recorded as litres. Dividing by 1000 gives plausible values, so you may want them back. They are in removed.csv if you decide that.

**Kept but flagged, for you to check:**
- Zero readings: R0081, R0165, R0175, R0186. These could be real or failed reads.
- Future-year dates (2062): R0003, R0101. The litres look normal and the date does not enter the mean, so I left them alone.
- High values: R0044 (South House 9063) and R0093 (Mill 18510) are noted as pipe bursts. R0114 (Mill 17977), R0142 (Mill 17540), R0071 (School 12108) and R0154 (Workshop 3942) have no explanation. These pull the means up, particularly Mill, where the typical value is about 5000.
- Estimated readings ("could not get in"): R0005, R0009, R0039, R0094, R0161.

Dates in DD/MM/YYYY form were read as day first. This is consistent with the 13/10 and 29/10 entries.