import re,sys
rows=[l for l in open('/var/tmp/uvx-aq/RESULT-aq-raw.txt') if re.match(r'rep\d c\d ',l)]
cell={}
for l in rows:
  m=re.match(r'(rep\d) (c\d) \S+ \| .* \| rc (\d+) \| ran v(\S+)\s*\| simple reqs during cell (\d+) \| stderr has 2.0: (\d+)',l)
  if m: cell[(m[1],m[2])]=dict(rc=m[3],ran=m[4],simple=int(m[5]),s20=int(m[6]))
reps=[r for r in ('rep1','rep2') if cell.get((r,'c1'),{}).get('ran')=='1.0']
print('non-void reps',reps)
if not reps: sys.exit('ALL VOID: no rep ran v1 at c1')
L={'L1':(0.90,all(cell[(r,'c2')]['ran']=='1.0' for r in reps)),
   'L2':(0.75,all(cell[(r,'c3')]['ran']=='2.0' for r in reps)),
   'L3':(0.80,all(cell[(r,'c3')]['simple']>0 for r in reps)),
   'L4':(0.50,all(cell[(r,'c3')]['s20']>0 for r in reps))}
b=[]
for k,(p,o) in L.items():
  br=(p-(1 if o else 0))**2; b.append(br); print(k,'p',p,'outcome',o,'Brier',round(br,4))
print('mean Brier',round(sum(b)/len(b),4))
for k,v in sorted(cell.items()): print(k,v)
