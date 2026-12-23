"""How often is a flagged npm package's current version missing from its own malware advisory?

usage: python3 next_version.py modified_id.csv rows.jsonl   (the csv is https://osv-vulnerabilities.storage.googleapis.com/npm/modified_id.csv)
Newest 1,500 MAL-2026 ids by number. Reads osv.dev and the npm registry, installs nothing.
"""
import sys,json,re,urllib.parse
from concurrent.futures import ThreadPoolExecutor
import mal_names as m
ids=sorted({l.split(',')[1].strip() for l in open(sys.argv[1]) if ',MAL-2026-' in l},key=lambda i:-int(i.split('-')[2]))[:1500]
def one(i):
    try:
        a=m.get('https://api.osv.dev/v1/vulns/'+i)
        x=[x for x in a['affected'] if x['package']['ecosystem']=='npm']
        if not x or a.get('withdrawn'): return {'id':i,'state':'skip'}
        n=x[0]['package']['name']; L={v for y in x for v in y.get('versions',[])}
        allv=any(e.get('introduced')=='0' for y in x for r in y.get('ranges',[]) for e in r.get('events',[])) and not any('fixed' in e or 'last_affected' in e for y in x for r in y.get('ranges',[]) for e in r.get('events',[]))
        d=m.get('https://registry.npmjs.org/'+urllib.parse.quote(n,safe='@')); s=m.state(d)[0]; o={'id':i,'name':n,'state':s,'all_versions':allv,'published':a['published'],'campaign':bool(re.search(r'fake job interview|17665|17666|lure repositor',a.get('details','')))}
        if s=='live':
            t=d['dist-tags'].get('latest'); o|={'latest':t,'latest_at':d['time'].get(t),'listed':sorted(L)[:20],'latest_listed':t in L}
        return o
    except Exception as e: return {'id':i,'state':'err','e':repr(e)[:80]}
with ThreadPoolExecutor(6) as p, open(sys.argv[2],'w') as f:
    for r in p.map(one,ids): f.write(json.dumps(r)+'\n'); f.flush()
