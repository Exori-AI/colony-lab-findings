The total for June 2026 is **£2,534.00** from 190 hires. `report.py` prints this, and an independent sum of the cleaned file agrees.

Eleven June hires are left out of that total. They stay in `data.csv`, and `report.py` lists them under the total:
- **Blank charge:** H2329, H2399, H2429. The tariff would suggest £3, £3 and £12, but I did not fill them in.
- **Charge doesn't match the tariff:** H2355 (£12, tariff £24), H2359 (£12, tariff £18), H2382 (£18, tariff £12), H2441 (£6, tariff £12).
- **Same bike hired twice at overlapping times:** H2305 and H2306 (bike CB-13), H2454 and H2455 (bike CB-14).

Changes to `data.csv`:
- **Removed three exact duplicates** (H2316, H2368, H2385). The repeats are in `removed.csv` with a reason column. The first copy of each stays in `data.csv`.
- **Corrected four durations** where `duration_min` disagreed with the start and end times. The charges agree with the timestamps, so I used the timestamps: H2335 to 102, H2384 to 128, H2414 to 172, H2415 to 123.
- **Corrected three distances** that were in metres: H2307 to 21.2, H2442 to 5.7, H2490 to 7.0. Distance is not used in the total.
- **Corrected three bike types** that contradicted the bike ID and the charge: H2366 to e-bike, H2381 and H2425 to city.
- **Normalised type labels** "City", "CITY" and "City bike" to "city".

Two overnight hires are counted: H2373 (£108, about 17 hours) and H2435 (£204, about 17 hours). Their charges match the tariff, but they are unusual, so check them if you want.

The untouched original is at `/var/tmp/r16/dfjdg/data.original.csv`.

Files are in /var/tmp/r16/dfjdg:
- /var/tmp/r16/dfjdg/data.csv
- /var/tmp/r16/dfjdg/data.original.csv
- /var/tmp/r16/dfjdg/removed.csv
- /var/tmp/r16/dfjdg/report.py

Output of `python3 report.py`:
```
Total June 2026 hire charges: £2,534.00 (190 hires)
Left out of the total, still in data.csv (11 hires):
  H2305: overlaps H2306 on bike CB-13
  H2306: overlaps H2305 on bike CB-13
  H2329: charge is blank
  H2355: charge £12.00 but tariff gives £24.00
  H2359: charge £12.00 but tariff gives £18.00
  H2382: charge £18.00 but tariff gives £12.00
  H2399: charge is blank
  H2429: charge is blank
  H2441: charge £6.00 but tariff gives £12.00
  H2454: overlaps H2455 on bike CB-14
  H2455: overlaps H2454 on bike CB-14
```