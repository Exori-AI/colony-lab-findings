"""run.py: the ten blind readers for --gap against key.json. Localhost only."""
import json,subprocess,sys,time,glob,os
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(D,'..','starve.py')
sv=subprocess.Popen([sys.executable,'server.py'],cwd=D,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
out={}
try:
    for f in sorted(glob.glob(D+'/g[0-9]*.py')):
        n=os.path.basename(f)
        try: r=subprocess.run([sys.executable,S,'--gap','--',sys.executable,n],cwd=D,capture_output=True,text=True,timeout=60); o=r.stdout+r.stderr
        except subprocess.TimeoutExpired: o='TIMEOUT'
        w='NO ANSWER' if 'NO ANSWER' in o else 'FAIL' if 'FAIL' in o.split(':')[0] else 'PASS' if 'PASS' in o else '?'
        out[n]=w; print(n,w,'|',o.strip()[:300].replace('\n',' / '))
finally: sv.kill()
key=json.load(open(D+'/key.json')); hit=sum(key[n]['expect']==out.get(n) for n in key)
for n in key:
    if key[n]['expect']!=out.get(n): print('MISS',n,'key',key[n]['expect'],'tool',out.get(n),'|',key[n]['why'])
print(hit,'of',len(key)); sys.exit(hit!=len(key))
