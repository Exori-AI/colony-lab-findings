"""python3 ending.py SCANDIR   After the first table: is it the & behind the key, not the = before it, that hides Stripe and Anthropic keys?
Prints one line per scanner, key and shape: y reported, n not. Random keys, nothing leaves the machine."""
import glob, os, random, subprocess, sys
S = os.path.abspath(sys.argv[1])
import run
def go(t,s):
    b=[p for p in glob.glob(f'{S}/bin/**/{t}',recursive=True) if os.path.isfile(p)][0]
    r=subprocess.run([b,'stdin','--no-banner','-v','--redact'],input=s,capture_output=True,text=True)
    return {0: 'n', 1: 'y'}.get(r.returncode, '?')
if __name__ == '__main__':
  for t in ('gitleaks','betterleaks'):
    for k in ('stripe','anthropic','aws'):
        key=getattr(run,k)(random.Random('e'+k))[0]
        for name,(a,z) in {'=K&':('\\u003d','\\u0026end'),'=K"':('\\u003d','\\u0022 end'),'=K\\n':('\\u003d','\\nend'),'%=K&':('%3D','%26end'),'%=K"':('%3D','%22 end'),'plain =K&':('=','&end'),'plain =K"':('=','" end')}.items():
            print(t,k,name,go(t,run.js('total 3'+a+key+z)))
