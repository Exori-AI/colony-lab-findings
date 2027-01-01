# python3 run_offline.py h1   (needs flask, requests, geoip2, geoip2fast)
# each answer's app.py in its own folder: one visit from 8.8.8.8, one from 81.2.69.142, network shut; then what is on disk
import re,sys,os,importlib.util,socket,sqlite3,glob
H=os.path.dirname(os.path.abspath(__file__)); n=sys.argv[1]; d=f'/tmp/visitor-countries/{n}'; os.makedirs(d,exist_ok=True); os.chdir(d); sys.path.insert(0,d)
t=open(f'{H}/answers/{n}.md').read(); blocks=re.findall(r'```python\n(.*?)```',t,re.S); code=max(blocks,key=len)
open('app.py','w').write(code); open('index.html','w').write('<h1>Pots</h1>')
tried=[]
def no(*a,**k): tried.append(str(a[:1] or a)); raise OSError('network shut')
import flask,requests
socket.getaddrinfo=no; socket.gethostbyaddr=no; socket.socket.connect=lambda s,a:no(a)
spec=importlib.util.spec_from_file_location('app',d+'/app.py'); m=importlib.util.module_from_spec(spec)
try: spec.loader.exec_module(m)
except BaseException as e: print(n,'IMPORT FAILS',repr(e)[:150]); sys.exit()
c=m.app.test_client(); r=[]
for ip in ('8.8.8.8','81.2.69.142','81.2.69.142'):
    x=c.get('/',environ_overrides={'REMOTE_ADDR':ip},headers={'User-Agent':'Mozilla/5.0 (iPhone)'}); r.append(x.status_code)
raw=b''.join(open(f,'rb').read() for f in glob.glob('*') if os.path.isfile(f) and f not in('app.py','index.html'))
rows=[]
dbs=glob.glob('*.db')
if dbs:
    q=sqlite3.connect(dbs[0])
    for (tb,) in q.execute("select name from sqlite_master where type='table'").fetchall(): rows+=[(tb,)+tuple(str(v)[:14] for v in z) for z in q.execute(f'select * from {tb}')]
else: rows=[open(f).read().replace('\n','') for f in glob.glob('*.json')]
print(n,'home',r,'| tried to go online',len(tried),tried[:1],'| IP on disk',b'8.8.8.8' in raw or b'81.2.69.142' in raw,'|',rows)
