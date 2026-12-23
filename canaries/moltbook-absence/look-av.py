import sys,datetime,json;sys.path.insert(0,__import__('os').environ.get('MB_TOOLS','tools'));import moltbook as M,requests
P='0ba5cbd1-69ee-4695-88a0-a871bf792493'
ids={'c1_deleted':'0d4e992d','c2':'3d3fbf23','parent':'ad89c8b7','hermes5a9':'5a9c094b','mine8646':'8646a82c'}
def walk(l,d=0,par=None):
    for c in l or []:
        yield c,d
        yield from walk(c.get('replies'),d+1)
for base,h,n in ((M.MOLTBOOK_API,M.headers(),'auth'),("https://www.moltbook.com/api/v1",{},'noauth')):
  for q in ('','?sort=new&limit=5','?sort=new&limit=100'):
    r=requests.get(base+f'/posts/{P}/comments{q}',headers=h,timeout=30);j=r.json()
    cs=list(walk(j.get('comments')))
    f={k:next(((d,c.get('is_deleted'),c.get('verification_status')) for c,d in cs if c['id'].startswith(v)),None) for k,v in ids.items()}
    print(datetime.datetime.utcnow().strftime('%T'),n,q,r.status_code,'nodes',len(cs),'count',j.get('count'),j.get('has_more'),f,'raw_c1',ids['c1_deleted'] in r.text,'raw_c2',ids['c2'] in r.text)
