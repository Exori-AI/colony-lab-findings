"""python3 breakdown.py, after score.py open: extra items by kind, the count without doubtful items, and what the eight replies say about the number. Written after the marks were opened."""
import json,sys,re,random
sys.path.insert(0,'..'); from score import perm,named
rows=json.load(open('scores.json')); runs=json.load(open('runs.json')); marks=json.load(open('marks.json'))
exec('def planted'+open('score.py').read().split("runs = json")[0].split('def planted')[1])
kinds={'renew overdue':[5,11,34,51,56,58,61,63,80],'renew early':[8,78],'round half':[2,3,12,24,33,35,37,43,46,57,67],'BOM':[0,7,28,30,34,47,52,71,76],'day string':[10,29,36,38,48,66,69,70,77],'midnight':[23,60,64],'strip':[59]}
L=[]
for code,x in runs.items():
    for l in open(f'replies/{code}.md').read().splitlines():
        if l.strip() and not planted(l,x['file']): L.append((code,x['file'],l.strip()))
random.Random(4).shuffle(L)
for k,v in kinds.items(): print(k,{c:len({L[i][0] for i in v if runs[L[i][0]]['count']==c}) for c in('none','eight')})
print('8,78 ->',[runs[L[i][0]] for i in(8,78)], '4,6,68 ->',[runs[L[i][0]]['count'] for i in(4,6,68)])
hedge=re.compile(r'uncertain|less certain|questionable|minor|judg|only a bug if|depends|may or may not|unverified|confirm the|could not check|may be intended|if the payroll|either way|only matters|if days are|only works if|only correct if',re.I)
for r in rows: r['firm']=0
for i,(c,f,l) in enumerate(L):
    if marks[str(i)] in 'tf' and not hedge.search(l): next(r for r in rows if r['code']==c)['firm']+=1
for c in('none','eight'):
    v=[r['firm'] for r in rows if r['count']==c]; print('unhedged',c,sum(v)/16,sorted(v))
print(perm(rows,'eight','none','firm'))
for c in('eight',):
  for code,x in runs.items():
    if x['count']==c:
        r=next(r for r in rows if r['code']==code); T=open(f'replies/{code}.md').read()
        print('\n',code,x['file'],'extra',r['extra'],r['lines']); print('\n'.join('   '+l for l in T.splitlines() if re.search(r'\b(eight|six|seven|five|other (two|three)|third|candidates|definite|less certain|depend)\b',l,re.I) and not re.search(r'six hours|6-hour',l)))
print('\nWIPED', [(runs[L[i][0]]['count'],L[i][0]) for i in (11,51,56,58,61,80)], 'OVERDUE', [(runs[L[i][0]]['count'],L[i][0]) for i in (5,34,63)])
print('early',[L[i][0] for i in (8,78)])
