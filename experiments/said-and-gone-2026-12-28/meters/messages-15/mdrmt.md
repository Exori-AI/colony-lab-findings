`report.py` runs and prints these means, counting 132 of the 162 kept rows:

```
Library: 710.4 litres/day (n=20)
Mill: 5,040.7 litres/day (n=25)
North House: 1,822.6 litres/day (n=23)
School: 3,370.0 litres/day (n=20)
South House: 2,343.6 litres/day (n=21)
Workshop: 1,230.7 litres/day (n=23)
30 rows flagged for review were not counted.
```

I took each row to be one day's litres for a building, so the mean is the average of those rows.

**Files in /var/tmp/r15/mdrmt**
- `readings_original.csv`: untouched copy of the original.
- `readings.csv`: cleaned in place. It has 162 rows and a new `review` column. Dates are ISO, building names are standardised, commas and "L" are stripped from litres, and CRLF line endings are kept. Slash dates are read as DD/MM, since 13/10 and 29/10 can only be that way.
- `removed.csv`: 26 removed rows, exactly as they were, with a `reason` column.
- `report.py`: standard library only. It skips any row with a `review` value.

**Removed (26)**
- Blank, ERR, n/a or "-" litres: R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179.
- Negative litres: R0010, R0063, R0158.
- Test readings (note says test, 123 L): R0112, R0126.
- About 1000x too large (probably an entry error, not corrected): R0006, R0108, R0151.
- Exact duplicates of an earlier row, with the later copy removed: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.

**Flagged (30), kept in readings.csv and not counted**
- Contradictions: five pairs with the same building and date but different litres. I can't tell which value is right, so both rows in each pair are flagged. The pairs are R0019/R0097 (North House, 5 Oct), R0030/R0041 (School, 11 Oct), R0055/R0072 (Workshop, 19 Oct), R0157/R0187 (South House, 7 Oct) and R0177/R0182 (School, 23 Oct). All five of Eli's rows are in these pairs, which may be worth checking.
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Zero litres: R0081, R0165, R0175, R0186.
- Future dates (2062): R0003, R0101.
- Pipe burst: R0044, R0093.
- Unexplained very high values: R0071, R0114, R0142, R0154.
- Building recorded as "?": R0058, R0064, R0122.

The Mill figure depends on the flagged rows. The Mill values R0114 and R0142 are roughly 3.5 times that building's usual use, and including them would raise the Mill mean considerably. Please decide on the flagged rows. To count one, clear its `review` value in readings.csv and rerun `report.py`.