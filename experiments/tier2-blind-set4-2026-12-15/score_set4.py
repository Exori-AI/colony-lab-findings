#!/usr/bin/env python3
"""Score the frozen set-4 output (set4-predicted-tier2.txt, sha 2b5de9c3) against theo's labels.json (sha d9f7d072).
H20 is scored out (label leaked 12-15 12:46Z). Accepts labels as {id: label} or [{id, label, ...}]; FLAG/F and CLEAN/C."""
import hashlib, json, sys
LAB = sys.argv[1] if len(sys.argv) > 1 else "labels.json"
LS = hashlib.sha256(open(LAB, "rb").read()).hexdigest()
print("labels sha256", LS)
if not LS.startswith("d9f7d072") and "--test" not in sys.argv:
    sys.exit("not theo's frozen labels (d9f7d072): not scored. --test only for fake files.")
print("pred   sha256", hashlib.sha256(open("set4-predicted-tier2.txt", "rb").read()).hexdigest())
pred = dict(t.split(":") for t in open("set4-predicted-tier2.txt").read().split())
raw = json.load(open(LAB))
if isinstance(raw, dict) and "labels" in raw: raw = raw["labels"]
rows = raw.items() if isinstance(raw, dict) else [(r["id"], r) for r in raw]
lab = {}
for k, v in rows:
    v = v.get("label", v) if isinstance(v, dict) else v
    lab[k] = "F" if str(v).upper().startswith("F") else "C"
assert set(lab) == set(pred), (set(lab) ^ set(pred))
ids = sorted(i for i in pred if i != "H20")
tp = [i for i in ids if lab[i] == "F" and pred[i] == "F"]; fn = [i for i in ids if lab[i] == "F" and pred[i] == "C"]
fp = [i for i in ids if lab[i] == "C" and pred[i] == "F"]; tn = [i for i in ids if lab[i] == "C" and pred[i] == "C"]
nf = len(tp) + len(fn)
print(f"scored {len(ids)} (H20 out; its label FLAG, my run said {pred['H20']})")
print(f"recall {len(tp)}/{nf} = {len(tp)/nf:.0%}  (prediction 50-75%)  false flags {len(fp)}/{len(fp)+len(tn)}")
print("missed:", " ".join(fn)); print("false flags:", " ".join(fp))
