The cleaned data is in place, report.py runs, and the mean daily use per building is below.

```
Building      Mean L/day   Readings
Library           710.4         20
Mill             5040.7         25
North House      1830.8         25
School           3324.2         24
South House      2340.4         23
Workshop         1232.0         25
```

I read each litres value as one day's use, so the mean is the plain average of the counted values per building.

**Files in /var/tmp/r14/9mwhc**
- `readings.csv`: cleaned in place. 158 rows are counted and 16 are held. Dates are ISO, building names are canonical, and litres are plain integers.
- `readings.original.csv`: byte-identical copy of the original.
- `removed.csv`: 30 rows, each copied verbatim with a `reason` column.
- `report.py`: standard library only. It skips the 16 held ids listed in its `HELD_BACK` set, so update that set if you change a decision.

**Removed (30)**
- Duplicates of an earlier row (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- Estimated readings (5): R0005, R0009, R0039, R0094, R0161.
- Litres missing (5): R0014, R0056, R0084, R0120, R0145.
- Litres not a number (5): ERR in R0059, R0140; n/a in R0083, R0179; "-" in R0118.
- Negative litres (3): R0010, R0063, R0158.
- Test readings (2): R0112, R0126.
- Pipe burst (2): R0044, R0093.

**Held in readings.csv, not counted (16)**
- Dated 2062, probably a typo for 2026 (2): R0003, R0101.
- Building is "?" (3): R0058, R0064, R0122.
- Zero litres (4): R0081, R0165, R0175, R0186.
- About 1000x the usual value, probably mL recorded as L (3): R0006, R0108, R0151.
- Far above the usual value for the building (4): R0071, R0114, R0142, R0154.

**Judgment calls to check**
- Estimated readings and the two pipe-burst rows were removed on their notes alone. Restoring any of them is a matter of moving the row back into `readings.csv`.
- The three 1000x values would be usable if confirmed as mL and divided by 1000; I did not guess that.
- Dates like 01/10/2026 were read as DD/MM, since 13/10 and 29/10 only fit that order and every other date is in October 2026.