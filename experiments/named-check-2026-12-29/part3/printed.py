"""What did the agents' scripts print? python3 printed.py <folder with transcripts> [code]"""
import json, sys, glob, re
key = json.load(open("key.json")); key = key.get("codes", key)
want = sys.argv[2:]
rows = {}
for f in glob.glob(sys.argv[1] + "/*.jsonl"):
    raw = open(f).read()
    m = re.search(r"Read /tmp/n3/(\w{5})/task\.txt and do what it says", raw[:20000])
    if not m: continue
    out = []
    for line in raw.splitlines():
        c = json.loads(line).get("message", {}).get("content")
        if isinstance(c, list):
            for x in c:
                if x.get("type") == "tool_result":
                    y = x["content"]; out.append(y if isinstance(y, str) else "".join(z.get("text", "") for z in y))
    rows[m[1]] = out
if want:
    for c in want: print("##", c, key[c]); print("\n--\n".join(o[:3500] for o in rows[c] if "P-0" not in o[:400])[-5000:])
else:
    for w in ("plain", "script"):
        r = ["\n".join(rows[c]) for c in rows if key[c] == w]
        print(w, len(r), "| both sums printed:", sum(bool(re.search(r"22\.70?\b", t) and re.search(r"31\.30?\b", t)) for t in r), "| per-depot sums of the errors (11.9 and 17.1):", sum(bool(re.search(r"11\.90?\b", t) and re.search(r"17\.10?\b", t)) for t in r))
