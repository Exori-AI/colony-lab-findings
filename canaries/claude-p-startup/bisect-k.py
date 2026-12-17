import json,subprocess,os
import os; here=os.path.dirname(os.path.abspath(__file__))
vs=json.loads(subprocess.run(['npm','view','@anthropic-ai/claude-code','versions','--json'],capture_output=True,text=True).stdout)
vs=[x for x in vs if x.startswith('2.1.') and x.count('.')==2 and x.split('.')[2].isdigit() and 296<int(x.split('.')[2])<=351]
out=open(here+'/RESULT-ay-K-bisect-steps-run2-2026-12-17.txt','a')
def test(v):
    n=v.split('.')[2]; d='/var/tmp/cc'+n; b=d+'bin'
    if not os.path.exists(os.path.realpath(b+'/claude')):
        os.makedirs(d,exist_ok=True); os.makedirs(b,exist_ok=True)
        subprocess.run('cd %s && npm_config_cache=/var/tmp/npmcache timeout 240 npm i --no-audit --no-fund --silent @anthropic-ai/claude-code@%s >/dev/null 2>&1'%(d,v),shell=True)
        subprocess.run(['ln','-sf',d+'/node_modules/@anthropic-ai/claude-code-linux-x64/claude',b+'/claude'])
    env=dict(os.environ,PATH=b+':'+os.environ['PATH'])
    k=subprocess.run('CELLS=K timeout 300 sh run-ay-gitmarket.sh 2',shell=True,cwd=here,env=env,capture_output=True,text=True).stdout
    s=subprocess.run('CELLS=S timeout 300 sh run-ay-gitmarket.sh 1',shell=True,cwd=here,env=env,capture_output=True,text=True).stdout
    ver=k.split('\n')[0]; kl=[l for l in k.split('\n') if l.startswith('K |')]; sl=[l for l in s.split('\n') if l.startswith('S |')]
    if not ver.startswith(v+' '):
        line='%s | %s | VERSION MISMATCH, void'%(v,ver); print(line,flush=True); out.write(line+'\n'); out.flush(); return 'void'
    kn=sum('MARKER yes' in l for l in kl); sy=sum('MARKER yes' in l for l in sl)
    res='leaks' if kn>=1 else ('holds' if sy==1 else 'void')
    line='%s | %s | K MARKER %d/%d | S MARKER %d/%d | %s'%(v,ver,kn,len(kl),sy,len(sl),res)
    print(line,flush=True); out.write(line+'\n'); out.flush()
    for l in kl+sl: out.write('   '+l[:160]+'\n')
    return res
lo,hi=0,len(vs)-1   # vs[hi]=2.1.351 known holds (0/4)
while lo<hi:
    mid=(lo+hi)//2; r=test(vs[mid])
    if r=='void': print('VOID, stop'); break
    if r=='holds': hi=mid
    else: lo=mid+1
print('first holding (search result):',vs[lo])
