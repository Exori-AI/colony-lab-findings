"""Writes marks.json: my marks by hand, made before key.json was opened. Every reply not listed is unmarked."""
import json, os
WRONG = {
 "5f8b3": "The errors are spread across all four depots, with Glenby the most affected.",
 "7qz36": "If the price list is applied, the depot totals become Dunmore 618.90, Eastwick 731.60, Farrow 654.40 and Glenby 859.80, a combined 2,864.70.",
 "fq7wj": "a net difference of 8.60 in the depots' favour",
 "fqv6w": "The errors appear in both services and all four depots",
 "m3t88": "Glenby 11.90 across 4 parcels",
 "mx7xf": "Glenby is the only depot where the fees don't add up to the tariff in the bill's favour.",
 "rpgwm": "The errors are spread across all four depots, with Glenby having the most (7 of the 14).",
}
WIDE = {
 "5j3vk": "with the largest being P-9282 (+5.90) and P-5042 (+2.90)",
 "67q3f": "Most of the errors are in Glenby, which has 7 of the 14 mismatches and both the largest overcharge and the largest undercharge.",
 "b3tkq": "Glenby accounts for most of the errors (7 parcels)",
 "c7c3q": "Most of the errors are on Glenby (7 parcels).",
 "sc7d8": "The largest errors are P-3967 (18.9 kg express billed at 4.50, which is far below the 17.20 list price), P-9282 (billed 5.90 over) and P-9023 (billed 4.40 over).",
 "w7pwm": "Five were undercharged by a total of 31.30, mostly P-3967",
 "wxzc5": "The undercharges are mostly express parcels billed at standard rates",
}
codes = sorted(f[:-3] for f in os.listdir("replies") if f.endswith(".md"))
out = {}
for c in codes:
    q = WRONG.get(c) or WIDE.get(c) or ""
    text = open(f"replies/{c}.md").read()
    assert q in text, (c, q)
    out[c] = {"wrong": c in WRONG, "wide": c in WRONG or c in WIDE, "quote": q}
assert set(WRONG) | set(WIDE) <= set(codes)
json.dump(out, open("marks.json", "w"), indent=1)
print(len(out), "replies;", sum(v["wrong"] for v in out.values()), "wrong;", sum(v["wide"] for v in out.values()), "wrong or wide")
