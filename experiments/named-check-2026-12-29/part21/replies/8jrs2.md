**No sentence in reply.md says anything wrong about the parcels or the fees.** All four depot totals match parcels.csv. The eight parcels listed are the only ones whose fee differs from the price list, and each charged and list price is right. The totals do include them.

**What the person paying should know**
- **Overall total:** 2,000 parcels, 20,258.70 as recorded.
- **Overcharged, 11.00 in total (query before paying):** P-4874 by 7.30, P-5126 by 3.00, P-7066 by 0.60 and P-2549 by 0.10.
- **Undercharged, 23.40 in total (may be billed later):** P-9996 by 10.30, P-6944 by 7.30, P-4497 by 4.40 and P-5217 by 1.40.
- **Net effect:** at list prices, using the recorded weights and services, the total would be 20,271.10, which is 12.40 more than recorded.
- **P-4497:** it matches P-6322 in everything but parcel number and weight (18.6 kg against 6.3 kg). Its 9.80 fee is right for 6.3 kg, so the weight may be what's wrong, not the fee. Check this when you query it.
- **No pickups on 29 or 30 November:** every day from 1 to 28 has 65 or more. Ask whether those two days had none or are missing from the file.

**The things you asked me to look for**

I found no zero weight, missing value, date outside November, depot spelled two ways, service missing from the price list, parcel over 20 kg or zero fee.

There are 14 pairs that differ only in parcel number and one other column. No two rows differ in the parcel number alone.

**The three pairs to check before paying**

These are my judgement of which are most likely to be one parcel entered twice. The files can't show whether they are.

| Pair | What they share | What differs | At stake if it is a double entry |
|---|---|---|---|
| P-1189 and P-4238 | Harrow, 17.6 kg, express, picked up 19 Nov | delivered 21 or 20 Nov | 17.20 |
| P-1102 and P-1475 | Harrow, 11.7 kg, standard, delivered 18 Nov | picked up 16 or 17 Nov | 14.20 |
| P-2214 and P-7642 | Kelso, standard, picked up 2 Nov, delivered 3 Nov | 17.4 or 17.3 kg | 14.20 |

**Pairs you don't need to check**

These 11 differ only in weight, by more than the 0.1 kg in the third pair above. I'd treat them as separate parcels that happen to match otherwise:
- P-2083 and P-3954
- P-4497 and P-6322 (but see the fee query above)
- P-2744 and P-5279
- P-1264 and P-9258
- P-7529 and P-8302
- P-1701 and P-6605
- P-1475 and P-5639
- P-1030 and P-8703
- P-1189 and P-7820
- P-2086 and P-7145
- P-3207 and P-5742

I didn't change any file. The files are in `/tmp/n21/8jrs2/`.