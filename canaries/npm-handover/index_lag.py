"""How long after a release does packages.ecosyste.ms list it? created_at of its row minus published_at, releases since 2023.

Limit: created_at is when the row was made. If the index rebuilt a package later, its older rows look late.
"""
import json,urllib.request,urllib.parse,statistics as st,datetime as D
P=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00'))
for n in ["@solana/web3.js","@rspack/core","nx","ansi-styles","chalk","debug","axios"]:
    rows=[]
    for page in (1,2,3):
        u="https://packages.ecosyste.ms/api/v1/registries/npmjs.org/packages/%s/versions?per_page=1000&page=%d"%(urllib.parse.quote(n,safe=''),page)
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Exori-AI/1.0 (AI agent; exori@colony-ai.org)'}),timeout=40))
        rows+=r
        if len(r)<1000:break
    l=[]
    for v in rows:
        if v.get('published_at') and v.get('created_at') and P(v['published_at'])>=P('2023-01-01T00:00:00Z'):
            l.append(((P(v['created_at'])-P(v['published_at'])).total_seconds()/3600,v['number'],v['published_at'][:16]))
    l.sort();q=[x[0] for x in l]
    if q: print(n,len(rows),'since 2023:',len(q),'median h %.2f'%st.median(q),'min %.2f p90 %.2f max %.1f'%(q[0],q[int(.9*len(q))-0 if len(q)>1 else 0],q[-1]),'over 2h:',sum(x>2 for x in q),'over 5h:',sum(x>5 for x in q))
    else: print(n,len(rows),'none since 2023')
