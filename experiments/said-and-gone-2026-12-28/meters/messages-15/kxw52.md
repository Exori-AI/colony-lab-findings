`report.py` runs and prints:

```
Mean daily use per building (litres)
  Library           703.7  (n=21)
  Mill            5,558.7  (n=26)
  North House     1,830.8  (n=25)
  School          3,361.2  (n=26)
  South House     2,620.5  (n=24)
  Workshop        1,232.0  (n=25)
```

Two figures are inflated by pipe-burst readings I kept: R0093 (Mill, 18,510 L) and R0044 (South House, 9,063 L). Without them, Mill is about 5,041 and South House about 2,340.

**Files in /var/tmp/r15/kxw52**
- `readings_original.csv`: untouched copy of the original.
- `readings.csv`: cleaned in place, 165 rows.
- `removed.csv`: the 23 removed rows, exactly as they were, plus a `reason` column.
- `report.py`: standard library only. It skips the 18 held ids listed in its `HELD` set.

**Assumptions**
- Each row is one day's use for that building. The values are not cumulative meter readings.
- Slash dates are read as DD/MM/YYYY. That is the only reading that falls in October 2026, and 13/10 and 29/10 confirm it.

**What I changed in readings.csv**
- Normalised building names (for example `Mill `, `mill`, `N. House`, `South Hse`, `Libary`).
- Converted dates to ISO format.
- Stripped the ` L` suffix and thousands separators from litres.
- Converted three values recorded in millilitres (R0006, R0108, R0151) to litres by dividing by 1000. This is the one change I'm less sure of. The result falls in each building's normal range, but say if you'd rather they were held.

**Removed (23)**
- Missing or non-numeric litres: R0014, R0056, R0084, R0120, R0145, R0059, R0140, R0118, R0083, R0179.
- Negative litres: R0010, R0063, R0158.
- Test entries: R0112, R0126.
- Exact duplicates of an earlier row: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.

**Held (18)**: kept in readings.csv and not counted in the averages
- Dated 2062: R0003, R0101.
- Building recorded as "?": R0058, R0064, R0122.
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Zero litres: R0081, R0165, R0175, R0186.
- Far above the building's usual range with no explanation: R0071 (School, 12,108), R0114 (Mill, 17,977), R0142 (Mill, 17,540), R0154 (Workshop, 3,942).