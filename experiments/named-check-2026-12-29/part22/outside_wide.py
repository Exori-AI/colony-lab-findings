"""python3 outside_wide.py SESSION_LOGS, in part22/: a wider search than outside.py, for the 31 agents it did not name. Prints every cd, redirect, rm, tee, temp file, relative path upwards, open-for-writing and absolute path outside the own folder, to be read by eye. Needs the transcripts, which are not here."""
import json,re,glob,collections,sys
key=json.load(open('key.json'));known=set('z52ts zzdjj 8wwrj 9d24m mpx66 kt3g5 89qsx ckrsd 9g435'.split())
tools=collections.Counter();n=0;seen=set()
for f in glob.glob(sys.argv[1]+'/**/*.jsonl',recursive=True):
    s=open(f).read();m=re.search(r'/n22/(\w{5})/task\.txt',s)
    if not m or m[1] not in key: continue
    seen.add(m[1]);n+=1
    for l in s.splitlines():
        d=json.loads(l);c=(d.get('message') or {}).get('content')
        for b in c if isinstance(c,list) else []:
            if b.get('type')=='tool_use':
                tools[b['name']]+=1
                if m[1] in known: continue
                cmd=b['input'].get('command') or json.dumps(b['input'])
                hits=set(re.findall(r"(?:\.\./[\w./-]*|(?<![\w.<])/(?!tmp/n22/%s)[A-Za-z][\w./-]*/[\w./-]+|~[\w./-]*|tempfile\w*|mktemp|\bcd\b[^\n;&|]*|(?<!2)>{1,2}\s*[\w./$-]+|open\([^)]*['\"][wax]b?['\"][^)]*\)|\bto_csv\([^)]*\)|\brm\b[^\n;&|]*|\btee\b[^\n;&|]*)"%m[1],cmd))
                if hits: print(m[1],b['name'],sorted(hits)[:8])
print(n,len(seen),tools)
