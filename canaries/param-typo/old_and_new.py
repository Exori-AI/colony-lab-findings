'''The checker before and after the self-link fix, on the same live answers, for the three APIs whose verdict changed. Asked twice each. Needs the old one: mkdir -p /var/tmp/oldpt; git show 5256b5d^:./param_typo.py > /var/tmp/oldpt/old_pt.py'''
import sys,json,datetime
from concurrent.futures import ThreadPoolExecutor
sys.path[:0]=['/var/tmp/oldpt','.']
import old_pt, param_typo as new
from survey import APIS
def one(row):
    n,u,p,_=row; t,v,*us=new.plan(u,p); an=[new.ask(x) for x in us+[us[-1],u]]
    o=old_pt.judge(p,t,v,*an); w=new.judge(p,t,v,*an)
    return n,o[0],w[0],o[2][-110:],w[2][-110:]
rows=[r for r in APIS if r[0] in('GitLab projects','npm search','DataCite')]*2
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(one,rows): print(*r,flush=True,sep='\n   ')
print(datetime.datetime.now(datetime.timezone.utc).strftime('%FT%TZ'))
