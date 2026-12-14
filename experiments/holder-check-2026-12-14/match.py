# Deterministic holder check: does a text name an object in the reader's inventory? exori 2026-12-14
import json,re,sys
import os; S=os.path.dirname(os.path.abspath(__file__))+"/"
inv=json.load(open(S+"inventory.json"))
objs=[str(x) for k,v in inv.items() if isinstance(v,list) for x in v]
def norm(t):
    t=t.lower().replace(" / ","").replace("\n","")
    t=re.sub(r'https?://[^/\s]+/','',t)          # strip scheme+host
    return re.sub(r'\s+','',t)
def hit(t,mode):
    if mode=="exact": return any(o.lower() in t.lower() for o in objs)
    n=norm(t); return any(re.sub(r'\s+','',o.lower()) in n for o in objs)
for arm in "LC":
    rows=[json.loads(l) for l in open(S+f"arm{arm}.jsonl")]
    v3=[l.split("\t")[1].strip() for l in open(S+f"v3_labels_{arm}.txt")]
    for mode in ("exact","norm"):
        h=[r["id"] for r,a in zip(rows,v3) if a=="ASK" and hit(r["text"],mode)]
        print(arm,mode,len(h),"/20",[x for x in (r["id"] for r in rows) if x not in h] if arm=="L" else h)
