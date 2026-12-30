"""python3 run_blind.py [cases.json | cases2.json]"""
import json,subprocess,sys,pathlib,tempfile
H=pathlib.Path(__file__).resolve().parent
T=str(H.parent/'pairgate.py')
cs=json.load(open(H/(sys.argv[1] if len(sys.argv)>1 else 'cases.json'))); ok=0
for c in cs:
    f=pathlib.Path(tempfile.mkdtemp(),'a.csv'); f.write_bytes(c['csv'].encode()) 
    r=subprocess.run(['python3',T,str(f),*c['args']],capture_output=True,text=True); o=r.stdout+r.stderr
    bad=[x for x in c.get('must_say',[]) if x.lower() not in o.lower()]+['NOT '+x for x in c.get('must_not_say',[]) if x.lower() in o.lower()]
    good=r.returncode==c['exit'] and not bad; ok+=good
    print('ok  ' if good else 'MISS',c['name'],'' if good else f'| exit {r.returncode} want {c["exit"]} | {bad} | why: {c["why"][:200]} | got: {o[:300]!r}')
print(ok,'of',len(cs))
